# ARA 1510 — Creador de Reclamaciones del Consumidor

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1510 logo">

> Convierte los hechos de la compra en una carta de reclamación clara y fechada, con puntuación de integridad y lista de pruebas.

## Qué hace

**Creador de Reclamaciones del Consumidor** (Python, local-first) — builds a structured consumer complaint letter. UI metaphor: *complaint envelope desk*, accent `#facc15`, dark premium glass dashboard. The web interface is complete in English (default), Portuguese and Spanish, with a visible EN/PT/ES selector and the preference saved in `localStorage`.

## Captura de la interfaz

![print](assets/print.png)

## Demostración determinista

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

## Cómo ejecutarlo

```bash
./bin/ara1510 serve          # http://127.0.0.1:15100
./bin/ara1510 --version
make check
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1510","porta":15100}`
- `GET /api/demo` → deterministic demo result (reference date 2026-12-18, fictional data)
- `POST /api/build` → JSON body like `exemplo/caso.json`

## Pruebas

```bash
make check   # tests + demo + chart diff + example command, in a clean copy too
```

Tests cover the domain core, the three interface languages (same i18n keys in EN/PT/ES, selector, saved preference) and the three linked READMEs.

## Privacidad

Se ejecuta solo en `127.0.0.1`, solo biblioteca estándar, cero dependencias, sin cuenta, sin telemetría y sin llamadas externas. Tu JSON queda en tu máquina.

## Límites honestos

Límite honesto: solo información general y organización — no es asesoramiento legal ni sustituye a un abogado, organismo de protección al consumidor, defensor del cliente bancario o autoridad oficial. Las reglas y plazos varían por país y contrato; verifica antes de actuar.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
