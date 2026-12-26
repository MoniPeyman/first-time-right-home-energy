# How to reuse
1. Copy this structure into a new repository.
2. Edit `company.yaml` (labels such as `{{COMPANY_NAME}}` are filled from it).
3. Edit `data/inputs.csv`. Keep the IDs; change values and status.
4. Run `python3 scripts/build.py` to rebuild the calculator.
5. Update the numbers in `README.md` and `report.md`; they are written by hand.

Status values: `ILLUSTRATIVE` (assumption for the example), `PUBLIC-SOURCE`, `INTERNAL` (company data), `MEASURED` (result of a test).

Internal or customer data belongs only in a private repository that the data owner has approved.
