# Customer journey: where errors start and where they show up
```mermaid
flowchart LR
  A[Enquiry] --> B[Site survey] --> C[Quote] --> D[Installation] --> E[Handover] --> F[First heating season] --> G[Service]
  B -. missed condition .-> F
  C -. unclear scope .-> D
  D -. workmanship or set-up .-> F
  E -. customer not instructed .-> G
```
| Stage | Possible error | Often noticed | Cheapest place to catch it |
|---|---|---|---|
| Survey | Unsuitable structure, moisture, electrical capacity missed | Installation day or later | Survey |
| Quote | Work left out or unclear | Before or during installation | Quote review |
| Installation | Incomplete filling, wrong set-up, missing protection | Weeks or months later | Before leaving the site |
| Handover | Settings and contacts not explained | First fault or first bill | Handover |

These are hypotheses to check against real revisit records, not observed frequencies.
