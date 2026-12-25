"""Universal adaptive temperature and thinking-effort decider.

Opt-in, stdlib-only, fail-open controller that inspects an incoming OpenAI- or
Anthropic-style chat request and chooses a task-appropriate ``temperature`` and
thinking effort/budget using either:

- ``systemone``: ``POST /v1/systemone`` (e.g. Kev-4B on Arc A380 :8096), using
  continuous probability-weighted temperature over bucket midpoints.
- ``openai``: ``POST /v1/chat/completions`` (any small OpenAI-compatible model).
- ``heuristic``: 0 ms rule-based fast path only.
- ``auto``: tries ``systemone`` first and falls back to ``openai`` if the
  endpoint responds with 404/405/501 (cached per instance).

If the decider endpoint is unreachable or times out, it fails open without
blocking or mutating the request beyond leaving defaults intact.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
import re
import time
from typing import Any
from urllib import error as urllib_error
from urllib import request as urllib_request

TEMP_BUCKET_MIDPOINTS: dict[str, float] = {
    "deterministic": 0.0,
    "low": 0.25,
    "balanced": 0.6,
    "creative": 0.95,
    "high": 1.15,
}

EFFORT_LEVELS: tuple[str, ...] = ("none", "min", "low", "medium", "high", "max")

EFFORT_BUDGET_TOKENS: dict[str, int | None] = {
    "none": 1,
    "min": 16,
    "low": 192,
    "medium": 640,
    "high": 2560,
    "max": None,
}

_SYSTEMONE_QUESTIONS: dict[str, dict[str, Any]] = {
    "temp_bucket": {
        "type": "choice",
        "instructions": "What sampling temperature best fits this user request?",
        "criteria": {
            "deterministic": "exact facts, code, JSON, math, tool calls",
            "low": "technical explanation, debugging, analysis",
            "balanced": "general assistant conversation, planning",
            "creative": "writing, brainstorming, storytelling",
            "high": "wild ideation, poetry, diverse exploration",
        },
    },
    "effort": {
        "type": "choice",
        "instructions": "How much internal thinking effort does this user request need?",
        "criteria": {
            "none": "greeting, thanks, trivial echo",
            "min": "very short lookup or simple yes/no",
            "low": "brief explanation or simple rewrite",
            "medium": "normal coding, summary, or multi-step task",
            "high": "hard debugging, architecture, complex reasoning",
            "max": "deep research, proof, intricate multi-file design",
        },
    },
}

_GREETING_RE = re.compile(
    r"^\s*(hi|hello|hey|yo|sup|thanks|thank you|thx|ok|okay|cool|great|bye|goodbye|ping|test)[!.?,\s]*$",
    re.IGNORECASE,
)

_JSON_STRICT_RE = re.compile(
    r"\b(return|output|respond|reply)\s+(only\s+)?(in\s+)?(valid\s+)?json\b|\bjson\s+only\b",
    re.IGNORECASE,
)

_CREATIVE_RE = re.compile(
    r"\b(write\s+a\s+(story|poem|song|script|essay)|brainstorm|creative|haiku|fiction)\b",
    re.IGNORECASE,
)

_HARD_RE = re.compile(
    r"\b(prove|theorem|architecture|refactor|deadlock|race condition|root cause|security audit|optimize)\b",
    re.IGNORECASE,
)

_TEMP_OPTION_KEYS = ("deterministic", "low", "balanced", "creative", "high")
_EFFORT_OPTION_KEYS = ("none", "min", "low", "medium", "high", "max")


@dataclass
class AdaptiveConfig:
    url: str = "http://127.0.0.1:8096"
    protocol: str = "auto"  # "auto" | "systemone" | "openai" | "heuristic"
    model: str = ""
    timeout_s: float = 2.0
    override: bool = False  # False = respect explicit client temperature / budget
    max_summary_chars: int = 1200


@dataclass
class AdaptiveDecision:
    temperature: float | None
    effort: str
    budget_tokens: int | None
    source: str  # "heuristic" | "systemone" | "openai" | "fallback" | "client"
    elapsed_ms: float


def _content_to_text(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                t = item.get("text")
                if isinstance(t, str):
                    parts.append(t)
        return "\n".join(parts)
    return ""


def extract_prompt_summary(req: dict[str, Any], max_chars: int = 1200) -> str:
    """Extract a compact summary of the latest user turn (plus system hint)."""
    if not isinstance(req, dict):
        return ""
    if isinstance(req.get("prompt"), str):
        return req["prompt"][-max_chars:].strip()
    if isinstance(req.get("input"), str):
        return req["input"][-max_chars:].strip()
    messages = req.get("messages")
    if not isinstance(messages, list):
        return ""
    last_user = ""
    sys_hint = ""
    for msg in messages:
        if not isinstance(msg, dict):
            continue
        role = msg.get("role")
        text = _content_to_text(msg.get("content")).strip()
        if not text:
            continue
        if role == "system" and not sys_hint:
            sys_hint = text[:200]
        elif role == "user":
            last_user = text
    combined = last_user if last_user else sys_hint
    if len(combined) > max_chars:
        combined = combined[-max_chars:]
    return combined


def _match_bucket_key(label: str, keys: tuple[str, ...]) -> str | None:
    low = label.strip().lower()
    for k in keys:
        if low == k or low.startswith(k + " ") or low.startswith(k + "("):
            return k
    return None


def _parse_systemone_response(data: dict[str, Any]) -> tuple[float | None, str]:
    answers = data.get("answers")
    if not isinstance(answers, dict):
        raise ValueError("systemone response missing answers")

    temp: float | None = None
    tb = answers.get("temp_bucket")
    if isinstance(tb, dict):
        probs = tb.get("probabilities")
        if isinstance(probs, dict) and probs:
            total_w = 0.0
            weighted = 0.0
            for label, p in probs.items():
                key = _match_bucket_key(str(label), _TEMP_OPTION_KEYS)
                if key is None:
                    continue
                try:
                    w = float(p)
                except (TypeError, ValueError):
                    continue
                if w > 0:
                    weighted += w * TEMP_BUCKET_MIDPOINTS[key]
                    total_w += w
            if total_w > 0:
                temp = round(max(0.0, min(1.5, weighted / total_w)), 3)
        if temp is None and isinstance(tb.get("choice"), str):
            key = _match_bucket_key(tb["choice"], _TEMP_OPTION_KEYS)
            if key is not None:
                temp = TEMP_BUCKET_MIDPOINTS[key]

    effort = "medium"
    ef = answers.get("effort")
    if isinstance(ef, dict) and isinstance(ef.get("choice"), str):
        key = _match_bucket_key(ef["choice"], _EFFORT_OPTION_KEYS)
        if key is not None:
            effort = key

    return temp, effort


def _parse_openai_response(data: dict[str, Any]) -> tuple[float | None, str]:
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices:
        raise ValueError("openai response missing choices")
    msg = choices[0].get("message") if isinstance(choices[0], dict) else None
    text = str((msg or {}).get("content") or "").strip()
    m = re.search(r"\{.*?\}", text, re.DOTALL)
    if m:
        parsed = json.loads(m.group(0))
        temp_raw = parsed.get("temperature")
        temp = round(max(0.0, min(1.5, float(temp_raw))), 3) if temp_raw is not None else None
        effort = str(parsed.get("effort", "medium")).strip().lower()
        if effort not in EFFORT_BUDGET_TOKENS:
            effort = "medium"
        return temp, effort
    raise ValueError(f"could not parse JSON decision from: {text[:120]!r}")


class AdaptiveDecider:
    """Thread-safe adaptive temperature and thinking-effort decider."""

    def __init__(self, config: AdaptiveConfig):
        self.config = config
        self._detected_protocol: str | None = (
            config.protocol if config.protocol in ("systemone", "openai", "heuristic") else None
        )

    def _heuristic(self, summary: str, req: dict[str, Any]) -> AdaptiveDecision | None:
        if _GREETING_RE.match(summary):
            return AdaptiveDecision(
                temperature=0.6,
                effort="none",
                budget_tokens=EFFORT_BUDGET_TOKENS["none"],
                source="heuristic",
                elapsed_ms=0.0,
            )
        rf = req.get("response_format")
        is_json_rf = isinstance(rf, dict) and rf.get("type") in ("json_object", "json_schema")
        if is_json_rf or _JSON_STRICT_RE.search(summary):
            effort = "low" if len(summary) < 300 else "medium"
            return AdaptiveDecision(
                temperature=0.0,
                effort=effort,
                budget_tokens=EFFORT_BUDGET_TOKENS[effort],
                source="heuristic",
                elapsed_ms=0.0,
            )
        return None

    def _heuristic_fallback(self, summary: str) -> tuple[float, str]:
        if _CREATIVE_RE.search(summary):
            return 0.9, "medium"
        if _HARD_RE.search(summary):
            return 0.25, "high"
        return 0.6, "medium"

    def _post_json(self, url: str, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        body = json.dumps(payload).encode("utf-8")
        request = urllib_request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib_request.urlopen(request, timeout=self.config.timeout_s) as resp:
                status = int(resp.getcode() or 200)
                raw = resp.read().decode("utf-8", errors="replace")
                return status, json.loads(raw) if raw else {}
        except urllib_error.HTTPError as e:
            return int(e.code), {}

    def _call_systemone(self, summary: str) -> tuple[int, AdaptiveDecision | None]:
        base = self.config.url.rstrip("/")
        payload = {"state": summary, "questions": _SYSTEMONE_QUESTIONS}
        t0 = time.monotonic()
        status, data = self._post_json(f"{base}/v1/systemone", payload)
        elapsed_ms = (time.monotonic() - t0) * 1000.0
        if status != 200:
            return status, None
        temp, effort = _parse_systemone_response(data)
        return 200, AdaptiveDecision(
            temperature=temp,
            effort=effort,
            budget_tokens=EFFORT_BUDGET_TOKENS.get(effort, 640),
            source="systemone",
            elapsed_ms=round(elapsed_ms, 1),
        )

    def _call_openai(self, summary: str) -> tuple[int, AdaptiveDecision | None]:
        base = self.config.url.rstrip("/")
        prompt = (
            "Respond ONLY with valid JSON: "
            '{"temperature": <0.0-1.2>, "effort": "none|min|low|medium|high|max"}\n'
            f"User request:\n{summary}"
        )
        payload: dict[str, Any] = {
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.0,
            "max_tokens": 48,
        }
        if self.config.model:
            payload["model"] = self.config.model
        t0 = time.monotonic()
        status, data = self._post_json(f"{base}/v1/chat/completions", payload)
        elapsed_ms = (time.monotonic() - t0) * 1000.0
        if status != 200:
            return status, None
        temp, effort = _parse_openai_response(data)
        return 200, AdaptiveDecision(
            temperature=temp,
            effort=effort,
            budget_tokens=EFFORT_BUDGET_TOKENS.get(effort, 640),
            source="openai",
            elapsed_ms=round(elapsed_ms, 1),
        )

    def decide(self, req: dict[str, Any]) -> AdaptiveDecision:
        summary = extract_prompt_summary(req, max_chars=self.config.max_summary_chars)
        t0 = time.monotonic()

        if not summary:
            return AdaptiveDecision(None, "medium", EFFORT_BUDGET_TOKENS["medium"], "fallback", 0.0)

        h = self._heuristic(summary, req)
        if h is not None:
            return h

        proto = self._detected_protocol or self.config.protocol
        if proto == "heuristic":
            temp, effort = self._heuristic_fallback(summary)
            return AdaptiveDecision(temp, effort, EFFORT_BUDGET_TOKENS[effort], "heuristic", 0.0)

        order: list[str]
        if proto == "systemone":
            order = ["systemone"]
        elif proto == "openai":
            order = ["openai"]
        else:
            order = ["systemone", "openai"]

        for candidate in order:
            try:
                if candidate == "systemone":
                    status, dec = self._call_systemone(summary)
                else:
                    status, dec = self._call_openai(summary)
                if dec is not None:
                    self._detected_protocol = candidate
                    return dec
                if status in (404, 405, 501) and proto == "auto":
                    continue
                break
            except Exception:
                break

        elapsed_ms = (time.monotonic() - t0) * 1000.0
        temp, effort = self._heuristic_fallback(summary)
        return AdaptiveDecision(
            temperature=temp,
            effort=effort,
            budget_tokens=EFFORT_BUDGET_TOKENS[effort],
            source="fallback",
            elapsed_ms=round(elapsed_ms, 1),
        )

    def _has_explicit_budget(self, req: dict[str, Any]) -> bool:
        for key in (
            "reasoning_budget_tokens",
            "thinking_token_budget",
            "thinking_budget",
            "thinking_budget_tokens",
        ):
            if req.get(key) is not None:
                return True
        return False

    def apply_strata(self, req: dict[str, Any], model_arch: str = "") -> AdaptiveDecision:
        """Apply decision in-place for Strata server requests (KV-cache safe)."""
        client_has_temp = req.get("temperature") is not None
        client_has_budget = self._has_explicit_budget(req)
        if not self.config.override and client_has_temp and client_has_budget:
            return AdaptiveDecision(
                temperature=float(req["temperature"]),
                effort="client",
                budget_tokens=None,
                source="client",
                elapsed_ms=0.0,
            )

        dec = self.decide(req)
        if (self.config.override or not client_has_temp) and dec.temperature is not None:
            req["temperature"] = dec.temperature
        if (self.config.override or not client_has_budget) and dec.budget_tokens is not None:
            req["reasoning_budget_tokens"] = dec.budget_tokens
        return dec

    def apply_llama(self, req: dict[str, Any]) -> AdaptiveDecision:
        """Apply decision in-place for llama-server requests."""
        client_has_temp = req.get("temperature") is not None
        client_has_budget = self._has_explicit_budget(req)
        if not self.config.override and client_has_temp and client_has_budget:
            return AdaptiveDecision(
                temperature=float(req["temperature"]),
                effort="client",
                budget_tokens=None,
                source="client",
                elapsed_ms=0.0,
            )

        dec = self.decide(req)
        if (self.config.override or not client_has_temp) and dec.temperature is not None:
            req["temperature"] = dec.temperature
        if self.config.override or not client_has_budget:
            if dec.budget_tokens is not None:
                req["thinking_budget_tokens"] = dec.budget_tokens
                req["reasoning_budget_tokens"] = dec.budget_tokens
        return dec
