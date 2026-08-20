# Nexora · Business Operations Decision & Process Intelligence Lab

Case fictício de **Business Operations Sênior** para uma empresa SaaS B2B. O projeto demonstra investigação de crescimento, aquisição, ativação, retenção, eficiência operacional, CRM, experimentação e Process Intelligence com BPMN 2.0.

> **Dados sintéticos.** A Nexora é fictícia; nenhum número representa uma empresa real.

## Arquitetura do repositório

O GitHub Pages é apenas a **decision layer**. O projeto não concentra código no `index.html`:

```text
index.html                 # shell do GitHub Pages
assets/
  styles.css               # design system / responsividade
  data.js                  # cenário sintético usado pela UI
  app.js                   # filtros, gráficos, simulador e BPMN
src/                       # implementação analítica em Python
  analytics/               # cohorts, survival, funnel, revenue, forecast
  crm/                     # CRM operations
  data_quality/            # contratos e confiabilidade
  decision/                # sizing, priorização e decision memo
  experiments/             # testes A/B
  process_intelligence/    # mining, conformance e métricas
sql/                       # marts e diagnósticos auditáveis
notebooks/                 # investigações reproduzíveis
docs/processes/            # 12 modelos BPMN 2.0
tests/                     # testes de métricas e consistência
data/                      # dados sintéticos (artefatos)
charts/                    # saídas renderizadas (artefatos)
```

## Como executar

Para visualizar o case, abra `index.html` ou publique a raiz no GitHub Pages. Os scripts usam caminhos relativos e não dependem de backend. Para reproduzir a camada analítica:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline.run_case
pytest -q
```

## Por que o HTML ficou pequeno

A UI foi separada em HTML, CSS e JavaScript; a lógica de negócio auditável permanece em Python/SQL/notebooks/BPMN. Isso representa melhor um projeto de dados/operations no GitHub e evita um repositório artificialmente classificado quase todo como HTML.

## Principais entregas

- Executive War Room e diagnóstico **What changed → Why → Financial impact → Decision**.
- CAC, LTV, payback, MRR bridge, NRR/GRR e growth accounting.
- Funil Lead → ICP → Trial → Activation → Paid → Retention.
- Cohorts, survival analysis e drivers de churn.
- Pipeline, forecast, stage aging e produtividade operacional.
- Customer 360, Voice of Customer e Next Best Action.
- Experimentation Lab com uplift, intervalo de confiança e guardrails.
- 12 processos AS-IS/TO-BE em BPMN 2.0 + Process Mining.
- Opportunity sizing, priorização e Decision Governance.

---

### Histórico/observações da versão anterior

# Nexora Business Operations — Growth, Retention & Process Intelligence

Case completo de **Business Operations Sênior** para uma empresa fictícia de SaaS B2B chamada **Nexora**, criada para simular uma operação comercial complexa de indústrias, distribuidoras e representantes. A plataforma fictícia conecta CRM, força de vendas, pedidos, e-commerce B2B, integrações ERP e automação operacional.

> **Importante:** todos os dados, clientes, métricas, processos, experimentos, comentários qualitativos e resultados são **100% sintéticos**. A Nexora é fictícia. O objetivo é demonstrar raciocínio, método e capacidade de transformar evidência em decisão — não reproduzir informações internas de qualquer empresa real.

## O que o projeto demonstra

- investigação de problemas abertos e formulação de hipóteses;
- métricas SaaS: MRR, ARR, NRR, GRR, churn, CAC, LTV, LTV:CAC e payback;
- aquisição e qualidade de coortes por canal;
- ativação, onboarding e Time-to-First-Value;
- retenção por coorte e survival analysis;
- CRM/RevOps: pipeline, stage aging, forecast quality, handoffs e Customer 360;
- análise quantitativa + qualitativa de churn;
- estatística aplicada e experimentação A/B;
- produtividade operacional, capacidade e backlog;
- **12 processos AS-IS/TO-BE** + Process Mining + RACI + controles;
- opportunity sizing e priorização financeira;
- Decision Simulator e governança de decisões;
- Python, SQL, notebooks, testes e documentação.

## Estrutura

```text
index.html                 # camada executiva / GitHub Pages
assets/                    # CSS, JS e identidade visual Nexora
src/                       # métricas, analytics, modelos, experimentos e processos
sql/                       # consultas por domínio
notebooks/                 # investigação reproduzível
data/raw/                  # bases sintéticas
data/processed/            # marts e resultados
docs/processes/            # BPMN, inventário, RACI e controles
tests/                     # testes de métricas e consistência
```

## Como usar

Abra `index.html` para a experiência executiva. Para reproduzir a lógica analítica, use os módulos em `src/`, consultas em `sql/` e notebooks. O projeto foi estruturado para que o dashboard seja a **Decision Layer**, e não o projeto inteiro.

## Tese do case

> Se a Nexora só pudesse financiar três alavancas nos próximos 90 dias, quais iniciativas aumentariam crescimento sustentável sem comprar receita de baixa qualidade?

A resposta é construída por evidências, não definida antes da análise.

## V9 — BPMN e filtros
- 12 processos desenhados em BPMN 2.0 com pool, raias, eventos, tarefas, gateways e sequence flows.
- Visualização padrão compara AS-IS e TO-BE; também é possível alternar cada visão isoladamente.
- Filtros de período, segmento e canal recalculam as camadas executiva, aquisição, pipeline, ativação, retenção, churn, produtividade, VOC, experimentação, recomendações e Customer 360.
- O filtro Retenção alterna entre visão de Logo e Receita nas métricas em que essa distinção é aplicável.
- Dados e processos são sintéticos para fins de demonstração.


## V9 · BPMN profissional
Os 12 processos possuem visualização AS-IS e TO-BE em BPMN 2.0 com pools, raias, eventos, tarefas, gateways XOR, sequence flows e message flows para participantes externos.

