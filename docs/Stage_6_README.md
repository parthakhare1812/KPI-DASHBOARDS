# Stage 6 — Quality Assurance

## Run tests locally
From project root:
`python src/run_qa_tests.py`

Results are written to `qa/Local_Test_Run.csv`.

## Artifacts
- `qa/Functional_Test_Cases_and_Results.csv`
- `qa/QA_Execution_Summary.json`
- `qa/Defect_Register.csv`
- `qa/QA_Risk_Register.csv`
- `qa/UAT_Test_Plan.csv`
- `docs/Stage_6_QA_and_UAT_Report.md`

## Integrity boundary
Automated checks cover data quality, formula reconciliation, aggregation, filter logic and CSV export round-trip. They do not prove browser-level UI behavior or independent human acceptance. UAT cases are prepared and remain pending execution.
