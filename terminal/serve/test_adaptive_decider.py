"""Unit tests for Strata's adaptive temperature and thinking-effort decider."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from adaptive_decider import (  # noqa: E402
    AdaptiveConfig,
    AdaptiveDecider,
    EFFORT_BUDGET_TOKENS,
    _parse_openai_response,
    _parse_systemone_response,
    extract_prompt_summary,
)


def test_extract_prompt_summary_prefers_last_user():
    req = {
        "messages": [
            {"role": "system", "content": "You are helpful."},
            {"role": "user", "content": "first"},
            {"role": "assistant", "content": "ok"},
            {"role": "user", "content": "Explain quantum tunneling briefly"},
        ]
    }
    assert extract_prompt_summary(req) == "Explain quantum tunneling briefly"


def test_heuristic_greeting_fast_path():
    decider = AdaptiveDecider(AdaptiveConfig(protocol="heuristic"))
    req = {"messages": [{"role": "user", "content": "hello!"}]}
    dec = decider.apply_strata(req)
    assert dec.source == "heuristic"
    assert dec.effort == "none"
    assert dec.budget_tokens == EFFORT_BUDGET_TOKENS["none"]
    assert req["reasoning_budget_tokens"] == 1
    assert req["temperature"] == 0.6


def test_heuristic_json_fast_path():
    decider = AdaptiveDecider(AdaptiveConfig(protocol="heuristic"))
    req = {
        "messages": [{"role": "user", "content": "Extract name and age. Return only valid JSON."}]
    }
    dec = decider.apply_strata(req)
    assert dec.source == "heuristic"
    assert dec.temperature == 0.0
    assert req["temperature"] == 0.0


def test_parse_systemone_weighted_temperature():
    data = {
        "answers": {
            "temp_bucket": {
                "choice": "balanced",
                "probabilities": {
                    "deterministic (exact facts, code, JSON, math, tool calls)": 0.5,
                    "balanced (general assistant conversation, planning)": 0.5,
                },
            },
            "effort": {
                "choice": "high (hard debugging, architecture, complex reasoning)",
            },
        }
    }
    temp, effort = _parse_systemone_response(data)
    assert temp == 0.3
    assert effort == "high"


def test_parse_openai_response():
    data = {"choices": [{"message": {"content": '{"temperature": 0.2, "effort": "low"}'}}]}
    temp, effort = _parse_openai_response(data)
    assert temp == 0.2
    assert effort == "low"


def test_auto_falls_back_from_systemone_501_to_openai():
    decider = AdaptiveDecider(AdaptiveConfig(url="http://127.0.0.1:9999", protocol="auto"))

    def fake_post(url, payload):
        if url.endswith("/v1/systemone"):
            return 501, {}
        return 200, {"choices": [{"message": {"content": '{"temperature": 0.1, "effort": "min"}'}}]}

    with patch.object(decider, "_post_json", side_effect=fake_post):
        dec = decider.decide({"messages": [{"role": "user", "content": "Summarize this paragraph"}]})
    assert dec.source == "openai"
    assert dec.temperature == 0.1
    assert dec.effort == "min"
    assert decider._detected_protocol == "openai"


def test_client_values_respected_when_override_false():
    decider = AdaptiveDecider(AdaptiveConfig(protocol="heuristic", override=False))
    req = {
        "messages": [{"role": "user", "content": "hi"}],
        "temperature": 0.99,
        "reasoning_budget_tokens": 500,
    }
    dec = decider.apply_strata(req)
    assert dec.source == "client"
    assert req["temperature"] == 0.99
    assert req["reasoning_budget_tokens"] == 500


def test_fail_open_on_unreachable_endpoint():
    decider = AdaptiveDecider(AdaptiveConfig(url="http://127.0.0.1:1", protocol="systemone", timeout_s=0.2))
    req = {"messages": [{"role": "user", "content": "Write a poem about rain"}]}
    dec = decider.apply_strata(req)
    assert dec.source == "fallback"
    assert req["temperature"] == 0.9
    assert req["reasoning_budget_tokens"] == EFFORT_BUDGET_TOKENS["medium"]
