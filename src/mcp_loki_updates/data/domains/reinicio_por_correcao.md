# Reinício por correção (rotina)

Domínio da **rotina** (conta de automação) que refaz, depois de uma correção `CL-N`, um caso parado em `aguardando_revisao`. Vale em `admissao`, `rescisao`, `ferias` e `folha_mensal` (a capacidade) e em `admissao`, `rescisao` e `folha_mensal` (o lote). Pela **rotina**, um caso refeito por correção só se refaz por um dos dois caminhos abaixo; **nunca** por `restart_case` simples, nem pelo caminho do insumo novo do cliente (`atualizar_por_insumo_do_cliente`): o motivo gravado seria falso e sem a trilha da correção. O reinício humano (`restart_case` pela pessoa com `decidir_chat`) não muda. Este domínio também chega a pessoas com `consultar` nesses processos: toda conduta abaixo (o que repetir, corrigir ou avisar) é da rotina; a pessoa só lê.

**Qual usar.** Com `reiniciar_por_correcao` em `meu_acesso` para a empresa e o processo do caso, use a **capacidade** (2.15.0): a proprietária a concedeu uma vez, a rotina escolhe os casos, um por chamada, sem lista nem teto de volume. Sem a capacidade, e só se a proprietária repassou `authorization_id` e o `expected_snapshot` de cada caso, use o **lote** (2.14.0, última seção): lista fechada, uso pontual. Sem nenhum dos dois, pare e avise a proprietária pela Caixa. O reinício nunca aprova, entrega nem cancela: o pacote refeito exige nova revisão e novo aceite humanos, e o payload do caso é preservado.

Toda operação usa o conector HTTPS `https://loki.izzicontabil.com.br/mcp`, com identidade, capacidades e escopo próprios da pessoa ou do executor. A harness lê, extrai, interpreta e prepara; envia parâmetros estruturados por JSON direto ou CSV tipado do contrato vigente; a proveniência detalhada é opcional. Originais permanecem na harness. Não restaure transporte operacional SSH/stdio nem empreste credencial humana à automação; o plugin não implementa transporte, autenticação ou renovação.

Se optar por preservar proveniência detalhada de um original sem enviá-lo, consulte `get_harness_source_contract()` no catálogo HTTPS. Quando oferecido, prepare `loki.harness-source/1` com `request_ref`, `reference` externa real, `content_hash` SHA256 declarado do original, `source_role=CLIENT_INPUT|HISTORICAL_SOURCE|OFFICIAL_REFERENCE`, `locator` e `foundation`; envie por `register_harness_source(case_id, request)` e releia por `get_harness_source(case_id, source_id)`. O recibo retorna `EXTSRC-...`, `kind=harness`, `source_kind=harness_manifest`, `content_hash`, `manifest_hash`, `manifest`, `original_archived=false` e `verification=authenticated_harness_declaration`. O Loki não verifica os bytes originais: registra a declaração autenticada da harness. Não anuncie download de original a partir de EXTSRC nem equivalência com documento arquivado. A fonte de cada campo usa `kind=harness`, `reference` igual ao ID EXTSRC retornado e o mesmo `content_hash`; não invente IDs ou altere hashes.

Fontes `kind=document` conservam o significado de documento já arquivado no Loki; `document.reference` seleciona uma fonte já registrada quando o contrato assim exigir. Caminho local, ID do Drive e hash isolado não são ID de fonte registrada. `kind=declaration` descreve somente uma declaração real com referência, localizador, fundamento e limites honestos. Não reclassifique documento como declaração para inventar uma qualificação, nem declare EXTSRC como DOC. A declaração informal autorizada do próprio request é válida quando a operação não exigir evidência específica. Se o consumidor ainda exigir anexação nova do original ou recusar o tipo harness, isso é lacuna contratual: preserve os dados preparados e peça adequação explícita da evidência estruturada pelo HTTPS, sem fabricar DOC nem enviar o original. Contrato indisponível e fonte insuficiente são pendências distintas.

`field_sources` é opcional. Informação informal ou implícita autorizada pode ser enviada em `data` sem anexo, manifesto ou hash por campo. O Loki registra automaticamente ator, data/hora, request e origem declarada. Preserve a distinção entre informado, inferido e confirmado; inferência contextual deve conservar sua justificativa quando disponível, sem virar documento lido ou confirmação independente. `kind=inference` e `kind=context` podem descrever inferência ou contexto sem hash e sem `foundation` obrigatório; preserve a justificativa quando disponível. Proveniência detalhada e EXTSRC são recursos opcionais: EXTSRC é opcional e não é pré-requisito universal. Não bloqueie cálculo ou registro inteiro pela ausência de fonte formal. Exija comprovante ou fundamento somente quando a operação específica o requerer e mantenha a pendência limitada ao resultado dependente.

## Reinício por capacidade `reiniciar_por_correcao` (2.15.0, ADR-045)

Vale quando `meu_acesso` mostrar `reiniciar_por_correcao` na empresa e no processo do caso, além de `consultar` e `operar_casos`. Concedida em outro processo (afastamento, por exemplo), a capacidade é inerte: `correction_capability_process_not_supported`. A rotina não precisa de Refresh do conector: o envelope viaja em `receive_case_data`, que já existe. O contrato do processo o anuncia em `get_process_contract` (`preparation.correction_capability_restart`).

**Ordem.**

1. `get_case(case_id)`: o caso tem de estar em `aguardando_revisao`; copie o `correction_snapshot` atual.
2. `receive_case_data(case_id, request=<envelope>)`. Campos do envelope `loki.case-restart-correction/1`, todos no `request`, sem campo a mais (campo desconhecido é recusado):
   - `schema_version`: `"loki.case-restart-correction/1"`;
   - `case_id`: igual ao argumento `case_id`;
   - `expected_snapshot`: 64 hex minúsculos, o `correction_snapshot` atual do caso (exigido a cada reinício);
   - `correction_code`: `CL-` e dígitos (`^CL-[0-9]+$`, até 24 caracteres);
   - `correction_kind`: `loki` (correção do Loki) ou `harness` (correção da harness);
   - `support_candidate_id`: obrigatório com `loki` (candidato de suporte aprovado e publicado) e ausente com `harness`;
   - `human_message`: texto que nomeia o `CL-N` (`CL-1` não casa em `CL-12`), até 20000 caracteres;
   - `request_ref`: `sha256-` e 64 hex minúsculos; **novo a cada reinício** (o corpo inclui snapshot e mensagem), e o mesmo, com o mesmo corpo, só ao repetir a chamada.
3. O recibo traz `case_id`, `status` (`em_preparacao`), `mode: "simple"`, `authority: "reiniciar_por_correcao"`, `correction_code`, `correction_kind`, `request_ref`, `previous_records_preserved`, `document_processing_version`, `requires_case_data`, `correction_snapshot` (o que o caso tem depois do reinício) e `replayed: false`. `requires_case_data: true` é caso legado: reenvie os dados pelo `receive_case_data` comum antes de seguir; `false` em `structured-v1`.
4. Siga o fluxo normal de dados e cálculo do processo (`run_prepared_case_workflow` em `admissao`, `rescisao` e `ferias`, quando o contrato o oferecer); em `folha_mensal`, `enqueue_case_workflow` com o `input_snapshot` e o `expected_snapshot` novos (releia `get_case`) e novo `request_ref`. A guarda abaixo conta qualquer job da empresa, inclusive o do próprio caso: reinicie e refaça primeiro os casos afetados de admissão, rescisão e férias da empresa e só depois enfileire a folha; job enfileirado por pessoa também bloqueia (repita depois).

Não rode a rotina de correção durante uma janela de publicação avisada: o reinício muda o censo de eventos e a publicação recusa (falha fechada).

**Repetição (`replayed`).** O mesmo `request_ref` com o corpo idêntico devolve o recibo gravado com `replayed: true` e não reinicia de novo: `replayed: true` quer dizer "já reiniciado antes", não é reinício novo. Releia `get_case`; em `em_preparacao`, o reinício valeu e o fluxo normal segue. A repetição **exige o acesso atual**: depois de revogação, suspensão ou de a concedente deixar de ser proprietária, ela é recusada (por exemplo `correction_capability_not_granted`), e a confirmação do reinício vem de `get_case`. O recibo é por conta: outra rotina com o mesmo `request_ref` não o obtém. O mesmo `request_ref` com corpo diferente é recusado (`correction_capability_request_ref_conflict`).

**Sem trava por caso e correção.** O servidor **não** impede que a mesma correção reinicie o mesmo caso mais de uma vez (o caso voltou à revisão, snapshot novo, `request_ref` novo), nem conta nem limita. Evitar o laço reinicia, recalcula, revisa, reinicia é da rotina: guarde o que já reiniciou por `CL-N` e não repita o mesmo caso sem fato novo. O `correction_code` é declarado por você e não é verificado contra registro algum (com `loki`, o candidato publicado não é amarrado ao código citado): a trilha registra o que foi declarado, então cite só correção que existe.

**Recusa** (resposta `BLOCKED` com `code`, salvo o `BUSY`; nada é gravado, e a recusa não deixa linha de auditoria).

- *Repetir depois.* `authorization_change_busy` (`status: "BUSY"`, `retry_after_seconds`): há mudança de acesso da rotina na fila (por exemplo, revogação ou suspensão), e o reinício novo cede a vez; repita a mesma chamada depois do intervalo devolvido, e se o acesso tiver sido retirado vêm os códigos de acesso abaixo. `correction_restart_company_job_pending` (`retryable: true`, `retry_after_seconds`, `pending_jobs`, `next_action: "retry_restart_later"`): a empresa tem job de folha na fila ou em execução (inclusive o do próprio caso); repita depois do `retry_after_seconds` devolvido; se persistir por mais de 1 hora, pare de repetir e avise a proprietária. Use sempre o valor devolvido, não um fixo.
- *Corrigir a chamada.* `case_snapshot_changed` (o caso mudou: releia `get_case`; se o caso segue em revisão e a correção ainda o afeta, repita uma vez com o `correction_snapshot` atual e `request_ref` novo; se mudar de novo, pare e avise a proprietária, porque o snapshot muda por ato humano no caso e repetir em laço atropela uma revisão em andamento); `correction_capability_message_requires_code` (a mensagem não nomeia o `CL-N`); `invalid_operational_request` com `errors` (formato do envelope: campo faltando ou a mais, snapshot, `CL-N`, `request_ref`, `support_candidate_id` presente com `harness` ou ausente com `loki`); `correction_restart_case_mismatch` (o `case_id` do envelope não é o do argumento); `correction_capability_request_ref_conflict` (acima); `correction_capability_candidate_not_published` (o candidato `loki` não está aprovado e publicado: confira o `support_candidate_id`; sem candidato publicado, pare e avise a proprietária; nunca troque `correction_kind` para `harness` para passar: o tipo declara de quem é a correção).
- *Parar e avisar a proprietária, pela Caixa, com o código.* `correction_capability_not_granted` (sem a capacidade nesta empresa e processo, ou retirada) e `lifecycle_authorization_revoked` (o acesso da rotina caiu entre a checagem de fora e a trava de escrita); rotina suspensa ou revogada: o caso comum é a autenticação recusada (HTTP 401 na chamada, e `invalid_client` ao pedir token novo), porque a suspensão consome as credenciais; não peça token em laço. Numa corrida chegam os erros de ferramenta `credencial_expirada_ou_revogada` ou `acesso_aguardando_aprovacao_ou_revogado`, que barram a chamada antes de qualquer operação; o erro de ferramenta `caso_inexistente_ou_nao_autorizado` (caso inexistente ou rotina sem `operar_casos` na empresa e no processo, o que inclui perda de acesso); `correction_capability_grantor_not_owner` (quem concedeu deixou de ser proprietária ativa; vale de novo quando ela voltar a ser, ou até uma proprietária ativa revogar e conceder de novo); `correction_capability_grant_origin_unrecorded` (a origem da concessão não está registrada); `correction_capability_requires_routine` (a conta que usou o envelope não é a rotina). Não insista. Em qualquer outro `code` ou erro não listado aqui, pare e avise a proprietária, pela Caixa, com o código, sem repetir.
- *Não é caso para este caminho.* `correction_capability_requires_review_state` (o caso não está em `aguardando_revisao`; em `aberto` e `em_preparacao` a rotina segue o fluxo normal), `restart_requires_effect_reconciliation` (o caso tem efeito), `case_simulation_refused` (simulação), `retired_execution_context` (contexto aposentado) e `correction_capability_process_not_supported` (processo fora de admissão, rescisão, férias e folha mensal): o caso fica com a pessoa.
- *Serviço desligado.* `correction_capability_disabled`: o interruptor global do serviço está desligado (decisão da engenharia, não da proprietária); pare e avise a engenharia pela Caixa. Os outros caminhos de reinício não são afetados.
- `correction_capability_receipt_drift` é defesa do servidor (nada é gravado): não repita em laço: pare e avise a engenharia, pela Caixa, com o código.

## Reinício em lote autorizado por correção (rotina, 2.14.0)

Vale quando a proprietária repassar `authorization_id` (`rst-` e 32 hex) e o
`expected_snapshot` de cada caso, após uma correção `CL-N`. A rotina (`consultar` e `operar_casos` no processo do caso, `admissao`,
`rescisao` ou `folha_mensal`; `atualizar_por_insumo_do_cliente` nem é exigida nem basta,
e `restart_case` simples **nunca** refaz o caso por correção: o motivo gravado seria falso)
reinicia **uma vez cada caso listado**, em `aguardando_revisao`, de forma simples, com o
payload preservado (sem `replace_process_inputs`): `receive_case_data(case_id,
request={schema_version: "loki.case-restart-authorized/1", authorization_id, case_id,
expected_snapshot, human_message})`, com `case_id` igual ao argumento, `expected_snapshot`
igual ao repassado e `human_message` que nomeia o `CL-N`. O recibo traz
`requires_case_data`: `true` em caso legado (reenvie os dados pelo `receive_case_data`
comum) e `false` em `structured-v1`. Depois, siga o fluxo normal: em `admissao` e
`rescisao`, `run_prepared_case_workflow`; em `folha_mensal`, `enqueue_case_workflow` com os
snapshots novos; o pacote novo exige nova revisão e novo aceite humanos.
Repetir o mesmo pedido devolve o recibo com `replayed: true`: releia `get_case`; em
`em_preparacao`, o reinício desta autorização valeu e o fluxo normal segue; se o caso já
voltou à revisão, não há segundo reinício: pare e avise a proprietária (autorização nova;
o item consumido não bloqueia). Entre a autorização e a execução, `prepare_case_review` pela primeira vez, `record_package_checks` e decisão registrada no caso gravam evento e invalidam o item: a execução devolve `case_snapshot_changed`; pare e avise a proprietária, sem mandar o snapshot atual (dá `correction_restart_snapshot_mismatch`). Ler caso, dossiê e documentos não invalida.
Não rode a rotina de correção durante uma janela de publicação do executor anterior: o
reinício muda o censo de eventos e a publicação recusa.

**Recusa** (`BLOCKED` com `code`; nada é consumido e o item segue aberto; não repita em
laço). Corrija sozinha só `correction_restart_snapshot_mismatch` (reenvie o snapshot do
recibo da concessão, não o atual do caso; se vier `replayed: true`, é o caso acima) e `correction_restart_message_requires_code` (a
mensagem nomeia o `CL-N`); nos limites diários (`correction_restart_authorization_daily_limit`
e `correction_restart_account_daily_limit`), espere o dia seguinte; `BUSY`
(`authorization_change_busy`): repita a mesma chamada. Em qualquer outro `code`
(`correction_restart_*`, `case_snapshot_changed`, `restart_requires_effect_reconciliation`,
`case_simulation_refused`, `lifecycle_authorization_revoked`) ou no erro de ferramenta
`caso_inexistente_ou_nao_autorizado` (sem escopo no caso), pare e avise a proprietária,
pela Caixa, com o código: a autorização aberta bloqueia uma nova do mesmo caso, e ela decide
entre revogar e autorizar de novo ou deixar o caso fora (o item fica aberto até vencer).
