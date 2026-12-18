# ARA 1510 — Construtor de Reclamação do Consumidor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1510 logo">

> Transforme os fatos da compra em uma carta de reclamação clara e datada, com nota de completude e lista de provas.

## O que faz

**Construtor de Reclamação do Consumidor** (Python, local-first) — builds a structured consumer complaint letter. UI metaphor: *complaint envelope desk*, accent `#facc15`, dark premium glass dashboard. The web interface is complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and the preference saved in `localStorage`.

## Print da interface

![print](assets/print.png)

## Demonstração determinística

```bash
./bin/ara1510 demo
./bin/ara1510 build exemplo/caso.json
```

```text
{
  "agente": "ara1510",
  "reference_date": "2026-12-18",
  "score": 100,
  "missing": [],
  "deadline": "2026-12-28",
  "letter": "2026-12-18\nTo: Loja Exemplo Ltd.\nFrom: Ana Example\nSubject: Complaint — Wireless headphones X200 (purchased 2026-11-02, amount 349.90)\n\nDear Sir or Madam,\nI am writing about Wireless headphones X200 purchased on 2026-11-02 for 349.90.\nWhat happened: The left earbud stopped working after three weeks and support closed the ticket without a repair.\nPrevious attempts to resolve this: 2.\nEvidence attached: invoice 12345, ticket 7781, photos of the defect.\nRequested resolution: Repair, replacement or full refund.\nPlease reply in writing by 2026-12-28 (10 calendar days) with a protocol number.\nKind regards,\nAna Example",
  "metrics": [
    {
      "label": "score /100",
      "value": "100"
    },
    {
      "label": "evidence",
      "value": "3"
    },
    {
      "label": "reply by",
      "value": "2026-12-28"
    }
  ],
  "rows": [
    "Completeness score: 100/100",
    "Missing fields: none",
    "Evidence items: 3",
    "Prior attempts: 2",
    "Suggested reply deadline: 2026-12-28"
  ],
  "notes": [
    "Keep the protocol number of every contact.",
    "Send by a channel that proves delivery and keep copies.",
    "General information only — not legal advice; consumer rules and deadlines vary by country."
  ],
  "chart": [
    {
   
…
```

## Gráfico

![chart](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1510 serve          # http://127.0.0.1:15100
./bin/ara1510 --version
make check
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1510","porta":15100}`
- `GET /api/demo` → deterministic demo result (reference date 2026-12-18, fictional data)
- `POST /api/build` → JSON body like `exemplo/caso.json`

## Testes

```bash
make check   # tests + demo + chart diff + example command, in a clean copy too
```

Tests cover the domain core, the three interface languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacidade

Roda só em `127.0.0.1`, só biblioteca padrão, zero dependências, sem conta, sem telemetria e sem chamadas externas. Seu JSON fica na sua máquina.

## Limites honestos

Limite honesto: apenas informação geral e organização — não é aconselhamento jurídico e não substitui advogado, órgão de defesa do consumidor, ouvidoria do banco ou autoridade oficial. Regras e prazos variam por país e contrato; verifique antes de agir.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
