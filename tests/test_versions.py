"""Versions express declared protocol compatibility, never remote tool discovery."""

from __future__ import annotations

from typing import Any

import pytest


def check(plugin: str | None = None, contract: str | None = None) -> dict[str, Any]:
    from mcp_loki_updates import InstructionsProvider

    return InstructionsProvider().check_version(plugin, contract)


@pytest.mark.parametrize(
    ("plugin", "contract", "compatible", "manual"),
    [
        (None, None, None, None),
        ("2.0.0", None, None, None),
        (None, "2.0.0", None, None),
        ("2.0.0", "2.0.0", True, False),
        ("1.1.7", "1.0.0", False, True),
        ("1.1.7", None, False, True),
        (None, "1.0.0", False, True),
        ("2.0.0", "3.0.0", False, True),
        ("2.0.0", "2.0.1", True, False),
        ("2.0.0", "2.6.3", True, False),
        ("2.0.0", "2.6.4", True, False),
        ("2.0.0", "2.6.5", True, False),
        ("2.0.0", "2.7.0", True, False),
        ("2.0.0", "2.7.1", True, False),
        ("2.0.0", "2.8.0", True, False),
        ("2.0.0", "2.9.0", True, False),
        ("2.0.0", "2.9.1", True, False),
        ("2.0.0", "2.9.2", True, False),
        ("2.0.0", "2.9.3", True, False),
        ("2.0.0", "2.9.4", True, False),
        ("2.0.0", "2.9.5", True, False),
        ("2.0.0", "2.9.6", True, False),
        ("2.0.0", "2.9.7", True, False),
        ("2.0.0", "2.9.8", True, False),
        ("2.0.0", "2.9.9", True, False),
        ("2.0.0", "2.10.0", True, False),
        ("2.0.0", "2.10.1", True, False),
        ("2.0.0", "2.11.0", True, False),
        ("2.0.0", "2.12.0", True, False),
        ("2.0.0", "2.13.0", True, False),
        ("2.0.0", "2.14.0", True, False),
        ("2.0.0", "2.15.0", True, False),
        ("2.0.0", "2.15.1", False, True),
        ("2.0.0-rc.1", "2.0.0", False, True),
        ("2.0.0+local.1", "2.0.0", True, False),
        ("2.0.0", "2.0.0-rc.1", True, False),
    ],
)
def test_compatibility_requires_evidence_for_both_dimensions(
    plugin: str | None,
    contract: str | None,
    compatible: bool | None,
    manual: bool | None,
) -> None:
    result = check(plugin, contract)
    assert result["compatible"] is compatible
    assert result["manual_update_required"] is manual
    assert result["refresh_tools_required"] is None
    assert result["mcp_contract_version"] == "2.15.0"


@pytest.mark.parametrize("invalid", ["", "v0.4.0", "0.4", "00.4.0", "0.4.0-01", "a", "1.0.0\n"])
def test_invalid_client_version_is_not_treated_as_unknown(invalid: str) -> None:
    result = check(invalid, "2.0.0")
    assert result["compatible"] is False
    assert result["manual_update_required"] is True
    assert result["compatibility"]["plugin"]["reason"] == "invalid_version"


def test_categorized_changes_and_fallback_do_not_claim_remote_tools_are_synced() -> None:
    result = check("2.0.0", "2.0.0")
    assert result["recommended_plugin_version"] == "2.15.0"
    assert set(result["changes"]) == {
        "backend",
        "instructions",
        "compatible_tools",
        "breaking_contract",
        "plugin",
    }
    assert result["changes"]["compatible_tools"] == [
        "loki_obter_instrucoes",
        "loki_verificar_versao",
    ]
    assert result["fallback_functions"] == ["meu_acesso", "get_operator_context"]
    assert result["refresh_tools_required"] is None
    assert result["tools_refresh_note"]


@pytest.mark.parametrize("plugin", ["2.15.1", "2.16.0", "3.0.0", "9.0.0"])
def test_future_plugin_version_remains_unassessed(plugin: str) -> None:
    result = check(plugin, "2.0.0")
    assert result["compatible"] is None
    assert result["manual_update_required"] is None
    assert result["compatibility"]["plugin"]["reason"] == "client_version_not_assessed"


@pytest.mark.parametrize(
    "plugin",
    [
        "2.3.1",
        "2.3.2",
        "2.3.3",
        "2.4.0",
        "2.5.0",
        "2.5.1",
        "2.5.2",
        "2.5.3",
        "2.5.4",
        "2.5.5",
        "2.6.1",
        "2.6.2",
        "2.6.3",
        "2.6.4",
        "2.6.5",
        "2.6.6",
        "2.6.7",
        "2.6.8",
        "2.6.9",
        "2.6.10",
        "2.6.11",
        "2.6.12",
        "2.7.0",
        "2.7.1",
        "2.8.0",
        "2.9.0",
        "2.9.1",
        "2.9.2",
        "2.9.3",
        "2.9.4",
        "2.9.5",
        "2.9.6",
        "2.9.7",
        "2.9.8",
        "2.9.9",
        "2.10.0",
        "2.10.1",
        "2.11.0",
        "2.12.0",
        "2.13.0",
        "2.14.0",
        "2.15.0",
    ],
)
def test_short_response_release_preserves_previous_and_current_clients(plugin: str) -> None:
    result = check(plugin, "2.3.0")
    assert result["compatible"] is True
    assert result["manual_update_required"] is False
    assert result["refresh_tools_required"] is None
