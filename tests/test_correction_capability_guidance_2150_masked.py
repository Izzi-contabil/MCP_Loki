"""Entrega das orientações da 2.15.0 (reinício por correção como capacidade, ADR-045)."""

import hashlib
import json
from pathlib import Path

from mcp_loki_updates import InstructionsProvider

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/loki-bootstrap"
OPERATOR = PLUGIN / "skills/operar-loki"
PROBLEMS = PLUGIN / "skills/registrar-problema-loki/SKILL.md"
DOMAINS = ROOT / "src/mcp_loki_updates/data/domains"
RELEASE = ROOT / "src/mcp_loki_updates/data/release.json"
LIMIT = 65536
NEW = "reinicio_por_correcao"
CAPACITY_TITLE = "## Reinício por capacidade `reiniciar_por_correcao` (2.15.0, ADR-045)"
BATCH_TITLE = "## Reinício em lote autorizado por correção (rotina, 2.14.0)"
OWNER_TITLE = "## Capacidade `reiniciar_por_correcao` (2.15.0, ADR-045)"


def flat(value: str) -> str:
    return " ".join(value.split())


def read(domain: str) -> str:
    return flat((DOMAINS / f"{domain}.md").read_text(encoding="utf-8"))


def assert_all(body: str, markers: tuple[str, ...]) -> None:
    for marker in markers:
        assert flat(marker) in body, marker


def capacity() -> str:
    guide = read(NEW)
    return guide[guide.index(flat(CAPACITY_TITLE)) : guide.index(flat(BATCH_TITLE))]


def owner() -> str:
    guide = read("aprovacoes")
    return guide[guide.index(flat(OWNER_TITLE)) :]


def bullet(section: str, label: str) -> str:
    """O item "- *label.*" da recusa, até o próximo item da lista."""
    start = section.index(f"- *{label}.*")
    rest = section[start + 1 :]
    stops = [rest.index(marker) for marker in (" - *", " - `") if marker in rest]
    return rest[: min(stops)] if stops else rest


def updates_text() -> str:
    return (ROOT / "docs/MCP_UPDATES.md").read_text(encoding="utf-8")


def test_versions_domain_metadata_and_hashes_follow_the_release() -> None:
    provider = InstructionsProvider()
    metadata = provider.metadata()
    assert metadata["provider_version"] == "0.4.42"
    assert metadata["instructions_version"] == "2.15.1"
    assert metadata["mcp_contract_version"] == "2.15.0"
    assert metadata["recommended_plugin_version"] == "2.15.0"
    assert metadata["minimum_plugin_version"] == "2.0.0"
    assert len(provider.domains()) == 16 and provider.domains()[-1] == NEW
    new = provider.get(NEW)
    assert new["version"] == "2.15.1" and new["updated_at"] == "2026-12-09"
    # A rotina não tem `decidir_chat`: o domínio exige só `consultar` em um dos quatro processos.
    assert new["permissions"] == {
        "capabilities": ["consultar"],
        "processes": ["admissao", "rescisao", "ferias", "folha_mensal"],
    }
    assert provider.get("aprovacoes")["permissions"]["capabilities"] == ["decidir_chat"]
    manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    assert manifest["version"] == "2.15.0"
    release = json.loads(RELEASE.read_text(encoding="utf-8"))
    assert release["updated_at"] == "2026-12-09"
    for category, prefix in (
        ("backend", "Contrato2.15.0"),
        ("instructions", "Instruções2.15.1"),
        ("plugin", "Plugin2.15.0"),
    ):
        entries = release["changes"][category]
        assert len(entries) == 2 and "docs/MCP_UPDATES.md" in entries[0], category
        assert entries[1].startswith(prefix), category
    assert "já publicado" in release["changes"]["backend"][1]
    assert "ainda fora de" not in json.dumps(release["changes"])
    # A lista guarda só a versão corrente (2.15.1); a nota da capacidade está em
    # docs/MCP_UPDATES.md.
    assert "reiniciar_por_correcao" not in release["changes"]["backend"][1]
    assert "reiniciar_por_correcao" in updates_text()
    assert "preparar_autorizacao" in updates_text()
    assert set(release["domains"]) == set(provider.domains())
    for name, hashes in release["domains"].items():
        for suffix, key in (("md", "content_sha256"), ("json", "metadata_sha256")):
            content = (DOMAINS / f"{name}.{suffix}").read_bytes()
            assert hashlib.sha256(content).hexdigest() == hashes[key], (name, suffix)
        assert len((DOMAINS / f"{name}.md").read_bytes()) <= LIMIT, name
    # O espaço aberto pelo domínio novo: a folha não volta a ficar no limite.
    assert LIMIT - len((DOMAINS / "folha_mensal.md").read_bytes()) >= 1000
    updates = (ROOT / "docs/MCP_UPDATES.md").read_text(encoding="utf-8")
    assert updates.startswith("# Atualizações MCP Loki — contrato 2.15.0")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert readme.startswith("# MCP Loki — contrato operacional 2.15.0")
    assert "ainda fora de" not in readme and "ainda fora de" not in updates


def test_general_notice_leads_with_the_2150_refresh_only_for_who_grants() -> None:
    guide = (DOMAINS / "geral.md").read_text(encoding="utf-8")
    assert guide.index("\n## ") + 1 == guide.index("## O que mudou nesta versão (2.15.1)")
    notice = flat(guide[: guide.index("## Reaproveitar respostas e causas persistidas")])
    assert_all(
        notice,
        (
            "**Exige ação da operadora (2.15.1):** nenhuma; só texto",
            "**Continua da 2.15.0:** atualizar o plugin instalado",
            "só para quem administra a rotina por `preparar_autorizacao`",
            "o enum de capacidades ganhou `reiniciar_por_correcao`",
            "**Refresh do conector e conversa nova**",
            "a rotina não precisa",
            "O domínio novo `reinicio_por_correcao` é da rotina",
            "**Continua da 2.14.0:** o reinício em lote já publicado (variante `restart_batch` "
            "de `preparar_autorizacao`; Refresh só de quem autoriza) segue válido",
            "seu roteiro da rotina mudou para `reinicio_por_correcao`",
            "o backend da capacidade já está publicado",
        ),
    )
    assert len((DOMAINS / "geral.md").read_bytes()) <= LIMIT


def test_owner_side_who_grants_where_it_acts_and_how_to_grant_and_revoke() -> None:
    text = owner()
    assert_all(
        text,
        (
            "O backend já está publicado",
            "**Refresh do conector e conversa nova** na conta de quem administra a rotina por "
            "`preparar_autorizacao` (concede, mantém, reduz ou suspende uma rotina que tenha a "
            "capacidade",
            "a rotina não precisa",
            # O que libera.
            "A rotina reinicia **sozinha, caso a caso**",
            "Não há autorização por lote, lista de casos nem teto de volume",
            "a concessão **é** o ato humano",
            # Os quatro processos; em outro, inerte.
            "Tem efeito em `admissao`, `rescisao`, `ferias` e `folha_mensal`",
            "concedida em outro processo é inerte",
            "`correction_capability_process_not_supported`",
            # Exclusiva de automação.
            "É exclusiva de conta de automação",
            "`capacidade_exclusiva_de_automacao`",
            "`capacidade_concedida_so_por_autorizacao`",
            # Só a proprietária acrescenta; as demais administradoras reduzem, suspendem e reativam.
            "**Só a proprietária** (conta de pessoa, papel `owner`, ativa) **acrescenta**",
            "`somente_proprietario_concede_reiniciar_por_correcao`",
            "mantém, reduz e revoga",
            "suspende a rotina e pode **reativar** uma rotina suspensa",
            "faz a capacidade voltar a valer",
            # Como conceder: substituição, delta com o limite do código, modelo e backfill.
            "`preparar_autorizacao`, que **substitui** a lista inteira (até 500 concessões)",
            "`prepare_authorization_addition`",
            "**até 100 empresas por chamada**",
            "modelo `@empresas-novas`",
            "**exige a proprietária como autora**",
            "sem pular nada em silêncio",
            # Como revogar.
            '`prepare_authorization_removal` com `capabilities: ["reiniciar_por_correcao"]`',
            "vale a qualquer administradora",
            "`correction_capability_grantor_not_owner`",
            "para até ela voltar a ser proprietária ativa",
            "`correction_capability_grant_origin_unrecorded`",
        ),
    )


def test_owner_side_what_stays_human_what_does_not_exist_and_the_brakes() -> None:
    text = owner()
    assert_all(
        text,
        (
            "**Continua humano.** Aprovar, entregar e cancelar",
            "preserva os dados do caso",
            "nova revisão e novo aceite humanos",
            "(1) Trava de um reinício por caso e correção",
            "a mesma correção pode reiniciar o mesmo caso mais de uma vez",
            "evitar o laço reinicia, recalcula, revisa, reinicia é do cliente da API",
            "(2) Verificação do código da correção",
            "declarado pela rotina",
            "a trilha registra o que foi declarado",
            "Revogar ou suspender a rotina: passa à frente dos reinícios novos",
            "os novos recebem `authorization_change_busy`",
            "O interruptor global do serviço, que **não é ato da proprietária** (é da engenharia)",
            "`correction_capability_disabled`",
            "A revogação da credencial de serviço da rotina",
            "`authority=reiniciar_por_correcao`",
        ),
    )
    # Capacidade e lote coexistem; o lote segue para o uso pontual, sem reescrever a seção antiga.
    assert_all(
        text,
        (
            "O **reinício em lote** (seção anterior, 2.14.0) continua para o uso pontual",
            "uma lista fechada de até 100 casos de uma empresa",
            "a rotina com a capacidade não precisa do lote",
        ),
    )
    assert "## Reinício autorizado em lote por correção: `restart_batch` (2.14.0, ADR-041)" in read(
        "aprovacoes"
    )
    # A rotina não lê `aprovacoes`: o roteiro dela fica no domínio próprio.
    assert "roteiro no domínio `reinicio_por_correcao`" in read("aprovacoes")
    assert "roteiro em `folha_mensal`, `admissao` e `rescisao`" not in read("aprovacoes")


def test_routine_envelope_fields_order_receipt_and_replay() -> None:
    text = capacity()
    assert_all(
        text,
        (
            "Vale quando `meu_acesso` mostrar `reiniciar_por_correcao` na empresa e no processo",
            "além de `consultar` e `operar_casos`",
            "`preparation.correction_capability_restart`",
            '`schema_version`: `"loki.case-restart-correction/1"`',
            "`case_id`: igual ao argumento `case_id`",
            "`expected_snapshot`: 64 hex minúsculos, o `correction_snapshot` atual do caso",
            "`correction_code`: `CL-` e dígitos (`^CL-[0-9]+$`, até 24 caracteres)",
            "`correction_kind`: `loki` (correção do Loki) ou `harness`",
            "`support_candidate_id`: obrigatório com `loki`",
            "ausente com `harness`",
            "`human_message`: texto que nomeia o `CL-N` (`CL-1` não casa em `CL-12`)",
            "`request_ref`: `sha256-` e 64 hex minúsculos; **novo a cada reinício**",
            "1. `get_case(case_id)`: o caso tem de estar em `aguardando_revisao`",
            "copie o `correction_snapshot` atual",
            "`requires_case_data: true` é caso legado",
            "`correction_snapshot` (o que o caso tem depois do reinício)",
            "`enqueue_case_workflow` com o `input_snapshot` e o `expected_snapshot` novos",
            "reinicie e refaça primeiro os casos afetados de admissão, rescisão e férias da "
            "empresa",
        ),
    )
    # Replay: recibo com `replayed: true`, mas só com o acesso atual; corpo diferente é recusado.
    assert_all(
        text,
        (
            "O mesmo `request_ref` com o corpo idêntico devolve o recibo gravado com "
            "`replayed: true`",
            '`replayed: true` quer dizer "já reiniciado antes", não é reinício novo',
            "A repetição **exige o acesso atual**",
            "depois de revogação, suspensão ou de a concedente deixar de ser proprietária, "
            "ela é recusada",
            "a confirmação do reinício vem de `get_case`",
            "O recibo é por conta",
            "`correction_capability_request_ref_conflict`",
        ),
    )


def test_routine_refusals_are_classified_by_conduct() -> None:
    text = capacity()
    later = bullet(text, "Repetir depois")
    assert_all(
        later,
        (
            '`authorization_change_busy` (`status: "BUSY"`, `retry_after_seconds`)',
            "mudança de acesso da rotina na fila (por exemplo, revogação ou suspensão)",
            "repita a mesma chamada depois do intervalo devolvido",
            "`correction_restart_company_job_pending`",
            "`retryable: true`",
            "`retry_after_seconds`",
            '`next_action: "retry_restart_later"`',
            "job de folha na fila ou em execução",
            "Use sempre o valor devolvido, não um fixo",
        ),
    )
    fix = bullet(text, "Corrigir a chamada")
    assert_all(
        fix,
        (
            "`case_snapshot_changed`",
            "`correction_capability_message_requires_code`",
            "`invalid_operational_request`",
            "`correction_restart_case_mismatch`",
            "`correction_capability_request_ref_conflict`",
            "`correction_capability_candidate_not_published`",
        ),
    )
    stop = bullet(text, "Parar e avisar a proprietária, pela Caixa, com o código")
    assert_all(
        stop,
        (
            "`correction_capability_not_granted`",
            "`lifecycle_authorization_revoked`",
            "`correction_capability_grantor_not_owner`",
            "vale de novo quando ela voltar a ser",
            "`correction_capability_grant_origin_unrecorded`",
            "`correction_capability_requires_routine`",
            "`acesso_aguardando_aprovacao_ou_revogado`",
            "`credencial_expirada_ou_revogada`",
            "`caso_inexistente_ou_nao_autorizado`",
            "o que inclui perda de acesso",
            "ou até uma proprietária ativa revogar e conceder de novo",
            "Não insista",
            "Em qualquer outro `code` ou erro não listado aqui, pare e avise a proprietária, "
            "pela Caixa, com o código, sem repetir",
        ),
    )
    # O que é "repita depois" não está entre os de "parar", e vice-versa.
    for code in ("authorization_change_busy", "correction_restart_company_job_pending"):
        assert code not in stop and code not in fix
    for code in ("correction_capability_not_granted", "lifecycle_authorization_revoked"):
        assert code not in later
    other = bullet(text, "Não é caso para este caminho")
    assert_all(
        other,
        (
            "`correction_capability_requires_review_state`",
            "`restart_requires_effect_reconciliation`",
            "`case_simulation_refused`",
            "`retired_execution_context`",
            "`correction_capability_process_not_supported`",
            "processo fora de admissão, rescisão, férias e folha mensal",
        ),
    )
    off = bullet(text, "Serviço desligado")
    assert_all(
        off,
        (
            "`correction_capability_disabled`",
            "interruptor global do serviço",
            "decisão da engenharia, não da proprietária",
            "avise a engenharia pela Caixa",
        ),
    )


def test_no_per_case_lock_no_code_verification_and_no_simple_restart_for_corrections() -> None:
    text = capacity()
    assert_all(
        text,
        (
            "**Sem trava por caso e correção.**",
            "O servidor **não** impede que a mesma correção reinicie o mesmo caso mais de uma vez",
            "Evitar o laço reinicia, recalcula, revisa, reinicia é da rotina",
            "O `correction_code` é declarado por você e não é verificado contra registro algum",
            "a trilha registra o que foi declarado",
            "Não rode a rotina de correção durante uma janela de publicação avisada",
        ),
    )
    intro = read(NEW)[: read(NEW).index(flat(CAPACITY_TITLE))]
    assert_all(
        intro,
        (
            "**nunca** por `restart_case` simples",
            "nem pelo caminho do insumo novo do cliente (`atualizar_por_insumo_do_cliente`)",
            "o motivo gravado seria falso",
            "**Qual usar.**",
            "use a **capacidade** (2.15.0)",
            "use o **lote** (2.14.0, última seção)",
            "O reinício nunca aprova, entrega nem cancela",
        ),
    )
    # A rotina não lê `aprovacoes`: o domínio dela é autossuficiente.
    assert "`aprovacoes`" not in capacity()
    assert "`aprovacoes`" not in read(NEW)[read(NEW).index(flat(BATCH_TITLE)) :]


def test_process_domains_point_to_the_new_domain() -> None:
    for domain in ("folha_mensal", "admissao", "rescisao"):
        guide = read(domain)
        assert "roteiro completo no domínio `reinicio_por_correcao`" in guide, domain
    for domain in ("admissao", "rescisao", "ferias"):
        assert (
            "Por causa de uma correção (`CL-N`) não use este caminho: veja o domínio "
            "`reinicio_por_correcao`."
        ) in read(domain), domain
    # `ferias` não menciona o envelope nem o lote (só o nome do domínio).
    ferias = read("ferias")
    for token in ("restart" + "_batch", "correction" + "_restart", "case-restart"):
        assert token not in ferias, token


def test_plugin_mirrors_the_release() -> None:
    workflows = flat((OPERATOR / "references/WORKFLOWS.md").read_text(encoding="utf-8"))
    skill = flat((OPERATOR / "SKILL.md").read_text(encoding="utf-8"))
    problems = flat(PROBLEMS.read_text(encoding="utf-8"))
    capacities = flat((OPERATOR / "references/CAPACIDADES_DP.md").read_text(encoding="utf-8"))
    section = workflows[workflows.index("## 2.15.0:") :]
    assert_all(
        section,
        (
            "`reinicio_por_correcao` (rotina, domínio novo",
            "O backend já está publicado (ADR-045)",
            "**Capacidade nova `reiniciar_por_correcao`**",
            "**Refresh do conector e conversa nova** só na conta de quem administra a rotina",
            "a rotina não precisa de Refresh",
            "**Só a proprietária acrescenta** a capacidade",
            "`loki.case-restart-correction/1`",
            "a repetição exige o acesso atual",
            "`authorization_change_busy` (`BUSY`) e `correction_restart_company_job_pending`",
            "Serviço desligado: `correction_capability_disabled` (engenharia)",
            "Trava de um reinício por caso e correção",
            "A rotina nunca usa `restart_case` simples nem o caminho do insumo do cliente",
            "O reinício em lote da 2.14.0 segue para o uso pontual",
        ),
    )
    assert (
        "Texto completo em `aprovacoes` (proprietária) e em `reinicio_por_correcao` (rotina)"
        in (workflows[workflows.index("## 2.14.0:") : workflows.index("## 2.15.0:")])
    )
    assert "Na 2.15.0" in skill and "Só a proprietária acrescenta a capacidade" in skill
    assert "Refresh do conector e conversa nova só na conta de quem administra a rotina" in skill
    assert "`reiniciar_por_correcao` (2.15.0)" in capacities
    assert "é exclusiva de conta de automação" in capacities
    assert "só a proprietária a acrescenta" in capacities
    for code in (
        "authorization_change_busy",
        "correction_restart_company_job_pending",
        "case_snapshot_changed",
        "correction_capability_not_granted",
        "lifecycle_authorization_revoked",
        "correction_capability_grantor_not_owner",
        "correction_capability_disabled",
        "invalid_operational_request",
    ):
        assert code in problems, code
    assert "Não há trava por caso e correção: o laço é do cliente" in problems
    # As duas cópias da skill de bootstrap seguem idênticas.
    assert (PLUGIN / "SKILL.md").read_bytes() == (
        PLUGIN / "skills/loki-bootstrap/SKILL.md"
    ).read_bytes()


def test_review_fixes_conduct_refresh_brakes_and_audience() -> None:
    text = capacity()
    fix = bullet(text, "Corrigir a chamada")
    assert "`caso_inexistente_ou_nao_autorizado`" not in fix
    assert (
        "`lifecycle_authorization_revoked` (o acesso da rotina caiu entre a checagem de fora"
        in text
    )
    assert "o caso comum é a autenticação recusada (HTTP 401" in text
    assert_all(
        fix,
        (
            "se o caso segue em revisão e a correção ainda o afeta, repita uma vez com o "
            "`correction_snapshot` atual e `request_ref` novo; se mudar de novo, pare e avise "
            "a proprietária",
            "repetir em laço atropela uma revisão em andamento",
            "nunca troque `correction_kind` para `harness` para passar: o tipo declara de quem "
            "é a correção",
        ),
    )
    assert "se persistir por mais de 1 hora, pare de repetir e avise a proprietária" in bullet(
        text, "Repetir depois"
    )
    assert "pare e avise a engenharia, pela Caixa, com o código" in text
    intro = read(NEW)[: read(NEW).index(flat(CAPACITY_TITLE))]
    assert_all(
        intro,
        (
            "Pela **rotina**, um caso refeito por correção só se refaz por um dos dois caminhos",
            "O reinício humano (`restart_case` pela pessoa com `decidir_chat`) não muda",
            "toda conduta abaixo (o que repetir, corrigir ou avisar) é da rotina",
        ),
    )
    assert (
        "reinicie e refaça primeiro os casos afetados de admissão, rescisão e férias da empresa "
        "e só depois enfileire a folha; job enfileirado por pessoa também bloqueia (repita depois)"
    ) in text
    owner_text = owner()
    assert_all(
        owner_text,
        (
            "na conta de quem administra a rotina por `preparar_autorizacao` (concede, mantém, "
            "reduz ou suspende uma rotina que tenha a capacidade",
            "Conceder em folha mensal ou férias estende o reinício automático por correção "
            "para além "
            "de admissão e rescisão; é decisão da proprietária, por empresa e processo",
            "passa à frente dos reinícios novos (os que já estão em execução terminam)",
            "Em rotina com mais de 500 concessões, `preparar_autorizacao` recusa (inclusive "
            "para suspender): use `prepare_authorization_removal`, até 100 empresas por "
            "chamada, ou peça à engenharia o interruptor global ou a revogação da credencial",
            "ou até uma proprietária ativa revogar e conceder de novo a capacidade",
        ),
    )
    assert "tem prioridade sobre os reinícios em andamento" not in owner_text


def test_suspension_arrives_as_refused_authentication_and_the_plugin_agrees() -> None:
    text = capacity()
    assert "`invalid_client` ao pedir token novo" in text
    assert "não peça token em laço" in text
    assert "Numa corrida chegam os erros de ferramenta `credencial_expirada_ou_revogada`" in text
    for path in (OPERATOR / "references/WORKFLOWS.md", PROBLEMS):
        assert "HTTP 401" in flat(path.read_text(encoding="utf-8")), path.name
