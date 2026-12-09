# MCP Loki — contrato operacional 2.15.0
Candidata **provider 0.4.42 / instruções 2.15.1** (contrato e plugin seguem 2.15.0), 09/12/2026:
entrega só de texto, sem Refresh do conector nem atualização do plugin. O domínio `folha_mensal`
ganha o reflexo no DSR com mais de uma verba na base (a verba sem lançamento soma zero quando
outra tem valor; enviar toda verba da base que a pessoa teve). Detalhe em `docs/MCP_UPDATES.md`.

Entrega anterior, **provider 0.4.41 / contrato, instruções e plugin 2.15.0**, 30/11/2026:
reinício por correção como capacidade delegada (`reiniciar_por_correcao`, ADR-045): a
proprietária concede à rotina, por empresa e processo, a capacidade de reiniciar sozinha,
caso a caso, um caso em `aguardando_revisao` citando o `CL-N`
(`receive_case_data` com `loki.case-restart-correction/1`), sem lista nem teto de volume. Tem
efeito em admissão, rescisão, férias e folha mensal; só a proprietária a acrescenta. O enum de
capacidades de `preparar_autorizacao` ganha um valor, então a conta de quem concede precisa
de **Refresh do conector e conversa nova** além de atualizar o plugin; a rotina não precisa. O
domínio novo `reinicio_por_correcao` (16 domínios) reúne o roteiro da rotina, inclusive o do
lote da 2.14.0, que saiu de `folha_mensal`, `admissao` e `rescisao`. O backend já está publicado
(Project-loki `origin/main` `72025010`).

Edição anterior **provider 0.4.40 / contrato, instruções e plugin 2.14.0**, 28/11/2026:
reinício autorizado em lote por correção (`restart_batch`, ADR-041): a proprietária
autoriza, por `preparar_autorizacao` e `aplicar_autorizacao`, uma lista fechada de casos em
`aguardando_revisao` (admissão, rescisão e folha mensal) e a rotina os reinicia por
`receive_case_data` com `loki.case-restart-authorized/1`, uma vez por caso. Não há
ferramenta nova nem capacidade nova: o schema de `preparar_autorizacao` ganha a variante
`restart_batch`, então a conta de quem autoriza precisa de **Refresh do conector e conversa
nova** além de atualizar o plugin; a rotina não precisa de Refresh. O backend já está
publicado (Project-loki `origin/main` `4b497231`, schema 0069). Quem reautoriza um caso cuja
autorização segue aberta revoga a autorização inteira antes.

Edição anterior **provider 0.4.39 / contrato, instruções e plugin 2.13.0**, 27/11/2026:
categoria eSocial na folha mensal e no cadastro do vínculo (sócio e estagiário não
são calculados; `categoria_esocial_nao_suportada`, `categoria_esocial_divergente` e
`categoria_sem_regime_clt` na criação de 13º, férias, rescisão, admissão e simulação
de rescisão). Não há ferramenta nova nem Refresh do conector: o `tools/list` não mudou,
e o `get_process_contract("alteracao_cadastral")` ganhou a propriedade opcional
`categoria_esocial` em `changes`; basta atualizar o plugin. O backend da categoria já
está em `main` do Project-loki (PRs #441 e #444).

Edição anterior **provider 0.4.38 / contrato, instruções e plugin 2.12.0**, 27/11/2026:
o Loki mudou de servidor e passa a responder em `https://loki.izzicontabil.com.br/mcp`
(o endereço anterior devolve 503); o conector de conta de pessoa precisa ser
recadastrado no endereço novo. O contrato mudou: há **ferramentas novas**
(`confirm_termination`, `preview_onboarding_vacation_balance_retirement` e
`retire_onboarding_vacation_balance`) e a capacidade `confirmar_rescisao` entra no
schema de `preparar_autorizacao`, então a conta da Ana precisa de **Refresh do conector e
conversa nova** além de atualizar o plugin. Sem Refresh próprio: razão social do caso
x cadastro (#432), férias reiniciadas pela rotina (#433), `categoria_esocial` do
intermitente (#434), contrato a prazo determinado (#436) e consignado sem linha no mapa
de verbas. Backend: Project-loki #432 a #438, em main `d0bcdd3d`.

Edição anterior **provider 0.4.37 / contrato, instruções e plugin 2.11.0**, 26/11/2026:
contrato aditivo, sem Refresh do conector (o hash do `tools/list` não mudou).
`prepare_authorization_addition` aceita também empresa que a conta já tem,
`prepare_authorization_removal` revoga pares ou a empresa inteira, o catálogo de rubricas
de rescisão passa a `loki.termination-rubric-catalog/2` com `get_dp_capabilities` só como
índice, e o onboarding ganha `adoption_effects` na linha aplicada e diagnósticos de nome e
de vigência. Backend: Project-loki #421, #422, #424 e #426, mescladas em main (867efb14).

Edição anterior **provider 0.4.36 / contrato, instruções e plugin 2.10.1**, 25/11/2026:
contrato aditivo, sem Refresh (simulação de rescisão sem caso de origem,
`loki.termination-simulation-create/2`; Project-loki #418 e #419).

Edição anterior **provider 0.4.35 / contrato, instruções e plugin 2.10.0**, 25/11/2026:
o schema de `preparar_autorizacao` ganha o valor `atualizar_por_insumo_do_cliente`
no enum de capacidades, **com Refresh do conector e conversa nova**. A rotina com a
capacidade (concedida pela Ana, só por `preparar_autorizacao`) reinicia por
`restart_case` o caso em revisão por insumo novo do cliente (admissão e rescisão) ou
por troca de motor (folha). Backend: Project-loki #411, #413 (13º: transcrição cadastral) e #414 (folha: divisor por linha, fator 1 ou 2), mescladas em main 55e110c1.

Edição anterior **provider 0.4.34 / contrato, instruções e plugin 2.9.9**, 24/11/2026:
contrato aditivo, sem ferramenta nova e sem Refresh. 13º (cobertura que o cálculo exige, 1ª parcela já paga,
horas só onde a norma coletiva é silente) e folha (recálculo em revisão por
`restart_case` simples, mês civil `folha_divisor_mes`, fórmulas do mapa).

Edição anterior **provider 0.4.33 / contrato, instruções e plugin 2.9.8**, 24/11/2026
(backend #395, #396, #397, #399, #400, #401 e #402 em `main` do Loki; #398 e
#403 não mudam texto):
contrato aditivo com uma ferramenta nova, `rectify_case_admission_date`. O
Refresh do conector só é necessário para essa ferramenta nominal; a mesma
retificação da data de admissão sai por `receive_case_data` sem Refresh. Os
schemas de dados novos chegam pelos contratos servidos. A rescisão ganha o
aviso da norma coletiva, o cumprimento parcial do aviso e o saldo pelos dias
efetivos; o 13º, a janela da média por empresa e os fatos opacos qualificados
pelo id; o cadastro, a troca de `parametrizacao` e do aquisitivo de saldo de
férias; a folha, o arredondamento do centavo por empresa. Cada texto vale
quando a resposta servida mostrar o sinal indicado. A operadora atualiza o
plugin. Wheel preparado não comprova publicação do backend, instalação ou uso.

Edição anterior **provider 0.4.32 / contrato, instruções e plugin 2.9.7**, 23/11/2026
(backend #387 publicado em `5b8de2b3`; #392 `70709d1a`, #393 `cefea294` e
#391 `0d2df471` em `main`): sem ferramenta nova e sem Refresh. Worker de folha
sem concessão por empresa e pendências `diferenca_*` do reajuste no dossiê.

Edição anterior **provider 0.4.31 / contrato, instruções e plugin 2.9.6**, 22/11/2026
(backend #382, #385 e #384 em `main`, `1e74e642`): contrato aditivo, sem
ferramenta nova e sem Refresh do conector.
Vai ao ar junto com a 2.9.5, no mesmo pacote do Loki. Correções calculadas da
DP atravessam o reinício da folha com `replace_process_inputs` e a revisão
mostra o estado de cada uma (`folha_mensal`); motor `folha-v33`, com todas as
folhas mensais não entregues recalculadas, conferidas e aceitas de novo, VT e
salário-família do admitido, férias do Loki e INSS do mês inteiro no contexto,
consignado e pensão do admitido (`folha_mensal`); férias pela CLT
(afastamento no aquisitivo, fracionamento com casos irmãos, gozo antecipado
calculado) e recibo por empresa (`ferias`, `afastamento`, `rescisao`,
`alteracao_cadastral`). O eSocial por empresa e a preparação fiscal saem do
`geral` e seguem em `alteracao_cadastral`. Cada texto vale quando a resposta
servida mostrar o sinal indicado. A operadora atualiza o plugin e prepara de
novo a revisão que recusar `pacote_mudou_desde_a_leitura`. Wheel preparado não
comprova publicação do backend, instalação ou uso.

Edição anterior **provider 0.4.30 / contrato, instruções e plugin 2.9.5**, 21/11/2026
(backend #376 e #379 em `main`; #378 e #372 aprovadas, ainda não mescladas):
contrato aditivo, sem ferramenta nova e sem Refresh do conector. Empresa nova
recebe sozinha o acesso do worker de folha e das rotinas com o modelo
`@empresas-novas`, e a rotina com `carga_historica` por empresa faz o
onboarding dela (`geral`); razão social da admissão pelo cadastro e reabertura
da admissão cancelada sem rastro (`admissao`); férias sobre o histórico com
`dados_ferias.data_calculo` obrigatória, `sem_reducao`, gozo antecipado e
abono fora do prazo (`ferias`, `afastamento`, `rescisao`); adoção da matrícula
do eSocial por um lote de onboarding por empresa (`alteracao_cadastral`,
`folha_mensal`, `admissao`). Cada texto vale quando a resposta servida mostrar
o sinal indicado, porque o backend pode chegar em partes. A operadora atualiza
o plugin; a conta da rotina pode precisar de conversa nova para ver as
ferramentas de onboarding. Wheel preparado não comprova publicação do backend,
instalação ou uso.

Edição anterior **provider 0.4.29 / contrato, instruções e plugin 2.9.4**, 20/11/2026
(backend #374 e #375): contrato aditivo, sem ferramenta nova e sem Refresh do
conector. Folha mensal no motor `folha-v32`: todas as folhas mensais não
entregues precisam ser recalculadas, conferidas e aceitas de novo (aviso
destacado no `geral`), e as correções de salário-família da v31 que
prevalecem são conferidas; salário-família pela remuneração devida no mês,
cota proporcional no mês de admissão e pendências novas com saída por
correção do operador; VT do admitido com o percentual uma vez sobre o salário
proporcional (`folha_mensal`). Empresa nova incluída no worker de folha pelo
comando aditivo `prepare_authorization_addition` (`geral`). A operadora
atualiza o plugin e recalcula as folhas. Vale quando a resposta servida
apresentar os campos; wheel preparado não comprova publicação do backend,
instalação ou uso.

Edição anterior **provider 0.4.28 / contrato, instruções e plugin 2.9.3**, 19/11/2026
(backend #368 e #370): contrato aditivo, sem ferramenta nova e sem Refresh do
conector. Folha mensal no motor `folha-v31`: todas as folhas mensais não
entregues precisam ser recalculadas, conferidas e aceitas de novo (aviso
destacado no `geral`); salário-família com o limite contra a base do INSS do
mês, pendências novas e saída por correção do operador depois da decisão da
DP; insalubridade paga pelos dias no mês de admissão (`folha_mensal`).
Simulação de rescisão com o estado histórico atual
(`historical_state: "current"`), com ressalvas e sem mexer no caso real
(`rescisao`). A operadora atualiza o plugin e recalcula as folhas. Vale quando
a resposta servida apresentar os campos; wheel preparado não comprova
publicação do backend, instalação ou uso.

Edição anterior **provider 0.4.27 / contrato, instruções e plugin 2.9.2**, 19/11/2026
(backend #365, #366 e #367): contrato aditivo, sem ferramenta nova e sem
Refresh do conector. Patch só da política de arredondamento do mapa de
rescisão, várias empresas numa versão, com a política inteira substituída e a
prévia `termination_policy_preview` mostrada antes do apply (`rescisao`);
recusa do 13º por fatos documentais com `blocking_facts`, qualificação do
`outro` pela cobertura da mesma ficha e o aviso de que ela muda o
`state_hash` do empregado (`decimo_terceiro`). A operadora só atualiza o
plugin. Vale quando a resposta servida apresentar os campos; wheel preparado
não comprova publicação do backend, instalação ou uso.

Edição anterior **provider 0.4.26 / contrato, instruções e plugin 2.9.1**, 18/11/2026
(backend #363): regras da DP de 18/11/2026, contrato aditivo só em texto
(`rule.admitted_on_base_date` e `declared_origins.transport_discount` em
`loki.salary-adjustment/1`), sem ferramenta nova e sem Refresh do conector.
Admitido no próprio dia da data-base sem reajuste, VT fora da diferença e
salário novo já registrado como o próprio reajuste (`reajuste_salarial`);
gozo de férias antigas com o fim do aquisitivo dentro do período (`ferias`);
um afastamento por atestado e licença-maternidade que não é falta
(`afastamento`); médias somadas entre empresas, em férias e no 13º
(`rescisao`, `decimo_terceiro`); matrícula do eSocial como identificador
oficial (`geral`, `alteracao_cadastral`). A operadora só atualiza o plugin.
Vale quando a resposta servida apresentar os campos; wheel preparado não
comprova publicação do backend, instalação ou uso.

Edição anterior **provider 0.4.25 / contrato, instruções e plugin 2.9.0**, 18/11/2026
(backend #358, #359 e #360): contrato aditivo, sem ferramenta nova e sem
Refresh do conector. Reajuste com `folha_bloqueante` e pendência de cadastro
que fecha no apply (`reajuste_salarial`); método do Domínio opt-in na
rescisão, médias com seis casas e por bloco de empresa e simulação com
`subreason` e conferência do `state_hash` (`rescisao`); data de admissão
errada pelo cancelamento e caso novo (`admissao`). A operadora só atualiza o
plugin. Vale quando a resposta servida apresentar os campos; wheel preparado
não comprova publicação do backend, instalação ou uso.

Edição anterior **provider 0.4.24 / contrato, instruções e plugin 2.8.0**, 18/11/2026 (Onda 2,
backend #343 a #355): contrato aditivo com duas ferramentas novas de onboarding
(revogação de desligamento) e schema alterado do worker de onboarding
(`restoration_declaration`, com `motivo` fechado). Aviso curto "o que mudou
nesta versão" no `geral`, separando o que exige Refresh do conector e conversa
nova (restauração de matrícula, troca de código Domínio e revogação de
desligamento, no `alteracao_cadastral`) do que não exige nada: folhas em
paralelo entre empresas, janela de publicação e contexto do mês no dossiê
(`folha_mensal`); `final_average` integral e `ajustar` no 13º
(`decimo_terceiro`); cobertura além do corte (`ferias`); patch de parcela no
mapa (`rescisao`); regras da DP no reajuste (`reajuste_salarial`). Vale quando
a resposta servida apresentar os campos; wheel preparado não comprova
publicação do backend, Refresh, instalação ou uso.

Edição anterior **provider0.4.23 / contrato, instruções e plugin2.7.1**,17/11/2026 (Onda 1,
backend #337, #338, #340, #341 e #342): contrato aditivo, sem ferramenta nova.
Domínio novo `folha_mensal` com a fila durável de um job pendente por empresa
(`company_job_pending`, enfileirar em série, sem gravar em outro caso da
empresa durante o job) e o diagnóstico da folha no dossiê (afastamento não
qualificado como causa primária, `leave_qualification`, `population_hash`);
13º por etapas no `decimo_terceiro`; matrícula omitida por padrão no
`create_case` (`matricula_funcionario_divergente`) no `geral`; códigos
`historical_*`, cobertura até o corte e lote revalidado em `ferias` e
`afastamento`. Vale quando a resposta servida apresentar os campos; wheel
preparado não comprova publicação do backend, instalação ou uso.

Edição anterior **provider0.4.22 / contrato, instruções e plugin2.7.0**,17/11/2026: processo
coletivo `reajuste_salarial` (feedback 71, backend #334) servido por
`get_process_contract` (`loki.salary-adjustment/1`), com prévia, exclusão e
reabertura como transportes de `receive_case_data`
(`loki.salary-adjustment-preview/1`, `-exclusion/1`, `-reopen/1`). Sem
ferramenta nova; o domínio novo `reajuste_salarial` e o guia
[REAJUSTE_SALARIAL.md](plugins/loki-bootstrap/skills/operar-loki/references/REAJUSTE_SALARIAL.md)
orientam a leitura do instrumento pela harness, a prévia, a decisão humana do
lote, a retomada até `APPLIED`/`PARTIAL`, as saídas, o pago declarado e as
pendências da folha X que ficam com a DP. Vale quando o contrato servido
apresentar a interface; wheel preparado não comprova publicação do backend,
instalação ou uso.

Edição anterior **provider0.4.21 / instruções e plugin2.6.12**,16/11/2026; contrato2.6.5
aditivo (campo opcional `dados_ferias.inicio_antes_de_feriado_source`, backend
#332): véspera de feriado recusa sem a decisão do cliente, tomada depois de o
DP informar o passivo (`ferias_inicio_antes_de_feriado`); com a decisão como
fonte, vira ressalva `clt_134_3_vespera_feriado` em `ressalvas.declaracoes_dp`
para aceite humano; início antes de feriado e do repouso exige as duas fontes;
recibos de componentes e consolidações de médias ficam obsoletos de novo,
inclusive os emitidos depois da 2.6.11. Vale quando a resposta servida e o
schema apresentarem o campo; wheel preparado não comprova publicação do
backend, instalação ou uso.

Edição anterior **provider0.4.20 / instruções e plugin2.6.11**,16/11/2026; contrato2.6.4
aditivo (campo opcional `dados_ferias.inicio_antes_de_repouso_source`, backend
#328): véspera de feriado sempre recusa (`ferias_inicio_antes_de_feriado`);
véspera do repouso semanal recusa sem a declaração do DP com o pedido do
cliente como fonte (`ferias_inicio_antes_de_repouso`), que vira ressalva
`ressalvas.declaracoes_dp` para aceite humano; recibos de componentes e
consolidações de médias anteriores ficam obsoletos e se refazem pelo fluxo
normal. Vale quando a resposta servida e o schema apresentarem o campo; wheel
preparado não comprova publicação do backend, instalação ou uso.

Edição anterior **provider0.4.19 / instruções e plugin2.6.10**,16/11/2026; contrato2.6.3
inalterado: job da folha bloqueado em `calculate` traz `diagnostic.errors` com
`field`, `index` (funcionário em `dados_folha.funcionarios`, base zero) e
`reason` fechado; `verba_nao_mapeada` traz `codigo` da rubrica. Vale quando a
resposta servida apresentar os campos; wheel preparado não comprova publicação
do backend, instalação ou uso.

Edição anterior **provider0.4.18 / instruções e plugin2.6.9**,15/11/2026; contrato2.6.3
inalterado: na preparação corrente, recusas de férias e de afastamento trazem
`errors` por campo (código de regra, `missing` ou `extra_forbidden`); a recusa
da prévia de população da folha traz `index` (base zero) e motivo fechado por
item; depois de `restart_case`, fontes da harness e anexos seguem em `get_case`
para reuso. Vale quando a resposta servida apresentar os campos; wheel
preparado não comprova publicação do backend, instalação ou uso.

Edição anterior **provider0.4.17 / instruções e plugin2.6.8**,14/11/2026; contrato2.6.3
inalterado: recusas de dados de férias e de afastamento trazem em `errors` o
campo exato e um código de regra (`ferias_...`, `afastamento_...`); a harness
corrige só o campo apontado e reenvia com novo `request_ref`. Vale quando a
resposta servida apresentar os campos; wheel preparado não comprova publicação
do backend, instalação ou uso.

Edição anterior **provider0.4.16 / instruções e plugin2.6.7**,14/11/2026; contrato2.6.3
inalterado: preservação de imports pelo cálculo de onde saiu o pacote da folha,
saldo da rescisão em mês comercial, conexão fechada com `/healthz` normal,
segunda ocorrência de férias, lote de políticas de mapa com arredondamento e
`case_write_constraints` com `field`/`reason`. Vale quando a resposta servida
apresentar os campos; wheel preparado não comprova publicação do backend,
instalação ou uso.

Edição anterior **provider0.4.15 / instruções e plugin2.6.6**,14/11/2026; contrato2.6.3
inalterado: recusas e prévias com motivo fechado — consumidor equivalente na
preservação de imports, prévia de população só por matrícula, afastamentos da
rescisão, chaves de `field_sources`, `subreason` da simulação, reinício sem
`preparation` e férias relacionadas. Vale quando a resposta servida apresentar
os campos; wheel preparado não comprova publicação do backend, instalação ou uso.

Edição anterior **provider0.4.14 / instruções e plugin2.6.5**,13/11/2026; contrato2.6.3
inalterado: correções do destrave de admissão após revisão — `next_action` do
recibo de retificação de nome, alcance só caixa/espaços/NFC, import documental
bloqueado por efeitos pendentes, dependente fora do acesso da conta e
cancelamento recusado por efeitos sem `next_action`. Vale quando a resposta
servida apresentar os campos; wheel preparado não comprova publicação do
backend, instalação ou uso.

Edição anterior **provider0.4.13 / instruções e plugin2.6.4**,13/11/2026; contrato2.6.3
inalterado: destrave de admissão — Beneficiários da ficha em várias linhas sem
truncar, retificação de nome diferente só em caixa/espaços e motivo das recusas
de reinício/conciliação. Vale quando a resposta servida apresentar os campos;
wheel preparado não comprova publicação do backend, instalação ou uso.

Edição anterior **provider0.4.12 / contrato, instruções e plugin2.6.3**,10/11/2026:
consulta mensal Dataprev pelo contrato servido, referência durável e aplicação
separada com CAS. O [guia público](plugins/loki-bootstrap/skills/operar-loki/references/DATAPREV_MENSAL.md)
conserva importação tipada e limites de autoridade/completude. Wheel preparado
não comprova publicação do backend, instalação ou acesso real.

Edição anterior **provider0.4.11 / contrato, instruções e plugin2.6.2**,09/11/2026:
orienta substituição delimitada de insumos de férias, saldo contextual no mês31
e política contextual de FGTS mensal. Recursos dependem dos contratos servidos
e da publicação do consumidor; configuração real e aceiteDP permanecem próprios.

Edição anterior **provider0.4.10 / contrato, instruções e plugin2.6.1**,09/11/2026: retomada autenticada de resposta corrente intake/procedure também após falha interna, preservando limites, memória e CAS. O consumidor e a publicação precisam de validação própria; não altera a rotina da Ana.

Edição anterior **provider0.4.9 / contrato, instruções e plugin2.6.0**,08/11/2026: conciliação aditivaONB, reaproveitamento de respostaDP após falha de schema, diagnóstico mensal persistido e representação explícita de afastamento no consumidor rescisório. O conteúdo depende da publicação do backend e dos contratos servidos; não comprova instalação ou aceite na rotina daAna.

O pacote `mcp-loki-updates` **0.4.39** entrega instruções **2.13.0** ao backend.
A entrega padrão é autenticada ao solicitante; Drive Izzi permanece opção futura
explícita, sem configuração ou ativação nesta entrega.

O plugin nativo `loki-orientacoes@loki-equipe` **2.13.0** contém bootstrap, leitores
externos e guias de operação. A distribuição não é um servidor independente.
OAuth, autorização, cálculos, banco, documentos e decisões pertencem ao Loki.

A orientação introduzida na edição2.5.4 continua: perguntas ao DP com nome+código reais e escopo da fonte,
preservando zeros, conflitos e partes independentes. As três skills pertinentes
e o domínio geral entregam o mesmo contrato; isso não comprova uso pelo modelo.

A edição2.5.2 acrescenta o roteiro de
[recursos de DP](plugins/loki-bootstrap/skills/operar-loki/references/CAPACIDADES_DP.md):
descoberta da prontidão mensal, histórico pelo lote existente, jobs duráveis,
nova preparação e parâmetros recentes. A seleção da folha da PR240 só se aplica
quando o contrato servido oferecer a rota. A edição orienta a nova preparação
de afastamento e o alcance salarial qualificado de mês civil30/divisor30 quando
o backend os oferecer; o pacote de instruções não publica essas capacidades.
O contrato atual é 2.9.8, aditivo; o mínimo2.0.0 permanece. Acurácia exige coorte e medição reais;
esta candidata local não atualiza conta, instalação ou agenda da Ana.

O Loki recebe dados estruturados, valida, calcula, gera documentos, registra e
entrega. Leitura de originais e comparação são externas. O operador consulta
`get_process_contract`, captura `get_case.input_snapshot` e envia `receive_case_data`
com dados, fontes opcionais, referência idempotente e snapshot esperado. Depois segue cálculo,
geração e revisão do contrato. Versões internas preservam auditoria; a empresa de
teste usa o mesmo fluxo e gates da operação comum.

A extensão2.3.0 é aditiva ao contrato2.0.0 e conserva o mínimo de plugin2.0.0.
A migração anterior de1.x foi incompatível: ferramentas antigas de extração, comparação e
execução especial foram retiradas. Clientes que declaram contrato/plugin1.x
precisam migrar. Cliente sem versão permanece desconhecido; bootstrap de identidade
não restaura ferramentas retiradas. O catálogo do aplicativo e a instalação no
operador exigem verificação própria. Esta árvore candidata não comprova deploy.

- [Contrato, migração e promoção](docs/MCP_UPDATES.md).
- [Skill operacional](plugins/loki-bootstrap/skills/operar-loki/SKILL.md) e
  [dados/fontes e retomada](plugins/loki-bootstrap/skills/operar-loki/references/WORKFLOWS.md).
- [Instalação e atualização](docs/DAILY_OPERATOR_UPDATES.md),
  [Codex Linux](docs/CODEX_LINUX_SETUP.md) e [ativação da rotina](docs/ANA_ROUTINE_ACTIVATION.md).
- [Leitores externos e limites](docs/LOCAL_READERS.md).

Para desenvolvimento use a `.venv` própria existente, Python3.11 e o lock vigente.
Valide testes apropriados, ruff e mypy antes de construir `uv build --wheel`.
Um wheel tem versão imutável. Promoção usa `scripts/promote.py` com destino explícito,
validação e proveniência honesta de HEAD/tree/dirty; não implanta nem muda OAuth.
Não substitua bytes sob a mesma versão. Lock, wheel, consumidor e publicação exigem
validação separada. Dados pessoais, fontes privadas e credenciais ficam fora do Git.

Os documentos de releases anteriores em `docs/` são históricos; não definem o
contrato operacional atual nem demonstram instalação, consumo ou aceite individual.

Compatibilidade da candidata0.4.6: fonte `loki-document-kit`0.2.0, com allowlist
operacional explícita e comandos para dados+fontes/conferência técnica. O kit0.1.0
usa escritores aposentados e precisa de migração separada. Não sobrescrever
artefatos, locks, pins ou assinaturas antigos. Esta candidata não comprova
instalação nem troca o executor da Ana. A compatibilidade básica do kit0.2.0 limita-se às operações2.0 que ele declara;
não comprova suporte aos novos escritores2.1. Build/promoção de consumidor e
backend continuam sujeitos aos gates de implantação.


Esta candidata orienta100%HTTPS em `https://loki.tominho.com/mcp`, com identidade
própria por pessoa/executor. A harness lê, extrai, interpreta e prepara; envia
parâmetros JSON/CSV tipado; proveniência detalhada é opcional. Originais permanecem na harness.
O resultado contém documentos quando gerados ou recibo persistido/relido para
atos sem documento, sem PDF artificial. Caso único, lote operacional e ajustes
da empresa exigem os contratos realmente oferecidos pelo catálogo HTTPS.
Exigência de novo anexo nativo, endpoint ausente ou identidade do executor não
provisionada é lacuna explícita; não use transporte alternativo nem reclassifique
fonte. Veja [WORKFLOWS.md](plugins/loki-bootstrap/skills/operar-loki/references/WORKFLOWS.md)
para estados, retorno e retomada; esta árvore não comprova publicação ou adoção.


`field_sources` é opcional. Informação informal ou implícita autorizada pode ser enviada em `data` sem anexo, manifesto ou hash por campo. O Loki registra automaticamente ator, data/hora, request e origem declarada. Preserve a distinção entre informado, inferido e confirmado; inferência contextual deve conservar sua justificativa quando disponível, sem virar documento lido ou confirmação independente. Proveniência detalhada e EXTSRC são recursos opcionais: EXTSRC é opcional e não é pré-requisito universal. Não bloqueie cálculo ou registro inteiro pela ausência de fonte formal. Exija comprovante ou fundamento somente quando a operação específica o requerer e mantenha a pendência limitada ao resultado dependente.

## Extensão eSocial2.3.0

Provider0.4.6, contrato2.5.0 e instruções/plugin2.5.2 preservam o mínimo2.0.0 e a
compatibilidade declarada de2.0/2.1; cliente desconhecido continua desconhecido.
A allowlist e as permissões dos domínios permanecem: consulte `geral` e
`alteracao_cadastral` para as cinco ferramentas HTTPS de modo fiscal e parâmetros.
Veja o roteiro nativo [ESOCIAL.md](plugins/loki-bootstrap/skills/operar-loki/references/ESOCIAL.md). A configuração de homologação
pode persistir por intenção de administrador humano; não transmite. Operação
permanece PENDING/recusada sem fila/executor fiscal, assinatura, representação
e recibo de homologação verificados. S-1005 local não comprova transmissão.
Perfis por estabelecimento/data usam os escritores empresariais com CAS,
origem opcional e releitura; seleção não comprova consumo financeiro.

Esta distribuição não provisiona acesso fiscal, não emite eventos pelo catálogo
HTTPS e não instala o plugin no operador. Wheels anteriores, inclusive0.3.0,
permanecem imutáveis; promoção/publicação exigem revisão e gates do consumidor.

## Correção da harness2.3.1 preservada

Provider0.4.6/instruções e plugin2.5.2 mantêm contratoMCP2.5.0 e mínimo2.0.0.
O helper offline `mcp-resource` salva bytes embutidos da resposta completa com
URI/SHA256/tamanho explícitos; os roteiros orientam seleção histórica tipada,
complemento somente de nome vazio pelo contrato e checks após leitura real.
Não há novo transporte, autofill de CTPS/CDI ou fórmula universal de avos.
Script e lock permanecem juntos; dependências não mudaram. Wheels0.4.1 e
anteriores continuam imutáveis. Esta candidata não comprova publicação,
instalação, carregamento ou execução real na Ana, nem muda agenda/credenciais.

## Comunicação2.5.0

Provider0.4.6/instruções e plugin2.5.2 orientam conclusão primeiro, pontos
essenciais e próxima ação, com alvo de60palavras no resumo. Ressalvas, evidências
e payloads completos permanecem; contrato2.5.0 e mínimo2.0.0 não mudam.
O Slack apresenta avisos compactos e a íntegra segue consultável pelo MCP.
Fonte, build, publicação, instalação no cliente e qualidade real são provas
separadas; esta alteração não atualiza a agenda ou a instalação da Ana.

## Refino e encaminhamento2.5.0

Pergunta curta na thread antes de hipótese; questão técnica exige resposta do
autor e consulta ao código, sem corrigir automaticamente. Procedimentos seguem
ao contato DP cadastrado (Rafa), uma vez. Estados internos e replay não geram
avisos repetidos. Triagem/correção e confirmações permanecem humanas e com gates.

Contrato2.5.0 acrescenta o comando HTTPS tipado `answer_problem` para resposta
de refino no chat autenticado do relator, com revisão/evento correntes, declaração
de apresentação e replay idempotente; não concede aprovação ou identidade Slack.


## Continuação com DP2.5.0

Resposta do contato DP convidado retoma somente o assunto solicitado. A memória
por assunto e os destinos propostos são consultáveis pelo suporteHTTPS; preparação
para Ana, configuração e desenvolvimento continuam sujeitos aos respectivos atos
autorizados. Novo ciclo exige proprietário humano, revisão/job correntes, assuntos
e motivo pelo contrato restart_problem_refinement. Uma pergunta/próximo passo por
mensagem, palavras comuns e alvo60palavras; sem progresso, nova menção ou repetição.
Esta versão não altera dados reais, sistema/agenda da Ana nem executa correções.
