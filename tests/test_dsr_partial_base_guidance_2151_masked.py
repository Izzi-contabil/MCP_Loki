"""Entrega da orientação 2.15.1: reflexo no DSR com base de mais de uma verba (só texto)."""

import hashlib
import json
from pathlib import Path

from mcp_loki_updates import InstructionsProvider

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/loki-bootstrap"
DOMAINS = ROOT / "src/mcp_loki_updates/data/domains"
RELEASE = ROOT / "src/mcp_loki_updates/data/release.json"
LIMIT = 65536
TITLE = "- **Reflexo no DSR com mais de uma verba na base** (2.15.1;"


def flat(value: str) -> str:
    return " ".join(value.split())


def test_payroll_guide_says_what_changed_what_stays_refused_and_what_to_send() -> None:
    guide = flat((DOMAINS / "folha_mensal.md").read_text(encoding="utf-8"))
    start = guide.index(TITLE)
    item = guide[start : guide.index("- **Percentual individual por pessoa**", start)]
    for marker in (
        "`base_composta_razao_quantidades`",
        "a verba da base **sem lançamento da pessoa soma zero** "
        "quando outra verba da base tem valor",
        "antes a folha inteira era recusada (`rubrica_base_sem_valor`)",
        "Sem **nenhuma** verba da base com valor a recusa continua",
        "não lance o reflexo de quem não teve a base",
        "O Loki não distingue verba que não ocorreu de verba que não foi enviada",
        "**envie toda verba da base que a pessoa teve no mês**",
        "a que faltar não gera recusa e o reflexo sai menor",
        "`company_setup.payroll_quantity_ratio.base.base_without_launch` em "
        "`get_company_onboarding_contract`",
        "Não vale para `base_composta_proporcional`, em que toda `rubricas_base` precisa de valor",
    ):
        assert marker in item, marker
    # A regra nova vem depois da que ela ressalva (base composta proporcional) e uma vez só.
    assert guide.index("- **Base da hora com outras verbas**") < start
    assert guide.count("soma zero") == 1


def test_general_notice_asks_nothing_of_the_operator_and_keeps_the_2150_one() -> None:
    guide = (DOMAINS / "geral.md").read_text(encoding="utf-8")
    assert guide.index("\n## ") + 1 == guide.index("## O que mudou nesta versão (2.15.1)")
    assert "## O que mudou nesta versão (2.15.0)" not in guide
    notice = flat(guide[: guide.index("## Reaproveitar respostas e causas persistidas")])
    for marker in (
        "**Exige ação da operadora (2.15.1):** nenhuma; só texto.",
        "Reflexo no DSR com base de mais de uma verba: `folha_mensal`.",
        "**Vale quando o Loki for publicado:** nada pendente; "
        "o cálculo do reflexo já está publicado.",
        "**Continua da 2.15.0:** atualizar o plugin instalado",
    ):
        assert marker in notice, marker
    order = (
        "**Exige ação da operadora (2.15.1):**",
        "**Vale quando o Loki for publicado:**",
        "**Continua da 2.15.0:**",
        "**Continua da 2.14.0:**",
    )
    positions = [notice.index(marker) for marker in order]
    assert positions == sorted(positions)
    assert len((DOMAINS / "geral.md").read_bytes()) <= LIMIT


def test_text_only_release_moves_instructions_and_provider_and_nothing_else() -> None:
    provider = InstructionsProvider()
    metadata = provider.metadata()
    assert metadata["provider_version"] == "0.4.42"
    assert metadata["instructions_version"] == "2.15.1"
    # Sem interface nova: contrato e plugin ficam onde estavam, e a operadora não atualiza nada.
    assert metadata["mcp_contract_version"] == "2.15.0"
    assert metadata["recommended_plugin_version"] == "2.15.0"
    assert metadata["minimum_plugin_version"] == "2.0.0"
    manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    assert manifest["version"] == "2.15.0"
    assert len(provider.domains()) == 16
    release = json.loads(RELEASE.read_text(encoding="utf-8"))
    assert release["updated_at"] == "2026-12-09"
    backend = release["changes"]["backend"][1]
    assert backend.startswith("Contrato2.15.0 mantido")
    assert "#459" in backend and "já publicado" in backend
    assert "base_composta_razao_quantidades" in backend and "sem Refresh do conector" in backend
    assert release["changes"]["instructions"][1].startswith("Instruções2.15.1: folha_mensal")
    assert release["changes"]["plugin"][1].startswith("Plugin2.15.0 mantido")
    for name, hashes in release["domains"].items():
        for suffix, key in (("md", "content_sha256"), ("json", "metadata_sha256")):
            content = (DOMAINS / f"{name}.{suffix}").read_bytes()
            assert hashlib.sha256(content).hexdigest() == hashes[key], (name, suffix)
        data = json.loads((DOMAINS / f"{name}.json").read_text(encoding="utf-8"))
        assert data["version"] == "2.15.1" and data["updated_at"] == "2026-12-09", name
    updates = (ROOT / "docs/MCP_UPDATES.md").read_text(encoding="utf-8")
    assert "## Candidata 0.4.42 / instruções 2.15.1 — 09/12/2026" in updates
    assert updates.index("## Candidata 0.4.42") < updates.index("## Candidata 0.4.41")
