# Report: quality without runaway after-sales cost

## 1. Problem
A growing installer has two pressures at once. Customers need faults fixed quickly. Every unplanned revisit uses crew time that could have gone into a new installation.

## 2. Evidence
| ID | Source | What it supports | Limit |
|---|---|---|---|
| I01 | [IEA: skilled renewable energy and efficiency workforce](https://iea.blob.core.windows.net/assets/5932ea78-49c5-4f51-8480-25f38bd7d015/EnsuringaSkilledRenewableEnergyandEnergyEfficiencyWorkforce.pdf) | Most surveyed firms in these fields already report labour or skills shortages, so rework competes for scarce people | Global, not specific to after-sales |
| I02 | [Bauherren-Schutzbund: heat pump faults](https://www.bsb-ev.de/fileadmin/user_upload/1_Startseite/Poltitik_und_Presse/Analysen_und_Studien/2026_Kurzstudie_Maengel_an_Waermepumpen.pdf) | Ten example cases; several trace back to installation or set-up, with repair costs in the thousands of euros | Selected examples, not frequencies |
| I03 | [Verbraucherzentrale Rheinland-Pfalz: 160 heat pump quotes](https://www.verbraucherzentrale-rlp.de/sites/default/files/2025-06/250605_vz-rlp_auswertung_wp_angebote.pdf) | Items left out of quotes can create extra costs later, so scope should be settled at survey | Quotes, not finished jobs |
| I04 | [UK National Audit Office: installation quality](https://www.nao.org.uk/wp-content/uploads/2025/10/energy-efficiency-installations.pdf) | Weak checking can leave serious insulation defects at scale | UK subsidy schemes, not Germany |

A wider scan of public customer feedback suggested that reachability and fault handling after installation are recurring pain points. That scan is not systematic, so it is treated here as a lead to test, not as proof.

## 3. Hypothesis
Part of the after-sales load comes from errors that could be prevented at site survey and installation. **Not proven.**

## 4. Method
Desk research, a journey map of where errors start and surface, and a simple monthly cost model with editable inputs ([data](data/inputs.csv)).

Avoided revisits = jobs × revisit rate × preventable share × catch rate
Net effect = avoided revisits × revisit cost − checked jobs × check hours × labour cost

## 5. Analysis (illustrative)
| | Check every job | Check high-risk jobs only |
|---|---|---|
| Revisits avoided per month | 3.6 | 2.5 |
| Revisit cost avoided | €1,620 | €1,134 |
| Cost of checking | €2,750 | €825 |
| Net per month | **−€1,130** | **+€309** |

Both options still use more crew hours than they free (about 36 and 5 hours a month): the targeted check saves money but does not yet add installation capacity.

Checking every job breaks even only if the check prevents about 51% of all revisits; the assumption here is 30%. The targeted option depends on the assumption that 30% of jobs contain 70% of preventable revisits. If risk is spread evenly, targeting does not help.

## 6. Recommendation
1. Record every revisit with a cause code before adding process.
2. Find out which job features predict revisits.
3. Pilot a short check on those jobs and compare with similar jobs without it.
4. Keep, change or drop the check based on the measured difference.
5. Separately, set a clear response time for faults; prevention does not remove the need for service.

## 7. Limits
No company data. Insulation-specific after-sales evidence is thin. Customer goodwill and warranty exposure are not priced, which may understate the value of checks.
