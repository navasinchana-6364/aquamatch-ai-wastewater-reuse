# AquaMatch AI
### AI-assisted industrial wastewater treatment-facility screening and treated-water reuse decision support

**AICW Fellowship 2.0 | Pilot project | Bengaluru, Karnataka**

AquaMatch AI organises public/local environmental records, industrial contact leads, treatment-facility references and future data-collection templates into one transparent screening workflow. It demonstrates how spreadsheet tools and Generative AI can help explain information and identify missing evidence.

> **Important:** The three local KSPCB records in this repository are drain/lake-inlet environmental samples, not factory effluent. The current project does not contain factory-specific influent/effluent data, verified facility acceptance limits, paired treatment results or buyer specifications. Therefore, it does not claim a confirmed treatment match or validated treatment recommendation.

## What is included
- `AquaMatch_AI_Pilot_Database.xlsx` — structured workbook with sample data, industry leads, CETP references and blank collection templates.
- `data/` — CSV exports for reproducible analysis.
- `dashboard/index.html` — standalone interactive dashboard; open in a browser.
- `dashboard/app.py` — Streamlit dashboard source.
- `analysis/exploratory_analysis.py` — reproducible descriptive analysis.
- `docs/METHODOLOGY_AND_DATA_DICTIONARY.md` — method, definitions and limitations.
- `docs/AI_PROMPTS_AND_VERIFICATION.md` — reusable AI prompts and verification log template.
- `docs/` — final synopsis and internship report.

## Quick start: open the dashboard
Open `dashboard/index.html` in a browser. No installation is needed.

## Run the Streamlit dashboard
```bash
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```
If running from the repository root, Streamlit reads the CSVs from `../data`.

## Run the analysis
```bash
pip install pandas
python analysis/exploratory_analysis.py
```

## Pilot findings (three environmental records only)
- pH: 6.5–7.3
- BOD: 56–203 mg/L
- COD: 227–517 mg/L
- TDS: 1,060–2,904 mg/L

These are not factory-specific readings and should not be treated as representative of all industries in the area.

PPT Video link
https://drive.google.com/file/d/1AL6XyvwMmQiXbNK4ftB_JFYK0KhP0v5j/view?usp=drivesdk


## Sources
1. CPCB, Jigani Industrial Area Action Plan: https://cpcb.nic.in/industrial_pollution/New_Action_Plans/CEPI_Action%20Plan_KIADB_Industrial_Area_Jigini.pdf
2. CPCB historical OCEMS public data: https://rtdms.cpcb.gov.in/publicdata/
3. CPCB CEMS portal: https://cems.cpcb.gov.in/
4. NWDP, Water Quality — Karnataka: https://nwdp.nwic.gov.in/dataset/water-quality-manual-karnataka
5. NWDP, CPCB surface-water physical parameters: https://nwdp.nwic.gov.in/en/dataset/surface-water-quality-manual-physical-parameters-cpcb
6. NWDP, CPCB surface-water chemical parameters: https://nwdp.nwic.gov.in/en/dataset/surface-water-quality-manual-chemical-parameters-cpcb
7. Government of Karnataka Economic Survey collection: https://data.opencity.in/organization/government-of-karnataka?groups=bengaluru&organization=government-of-karnataka&q=economic+survey
8. KSPCB dataset catalogue: https://data.opencity.in/dataset/?organization=karnataka-state-pollution-control-board-kspcb

## Responsible-use note
AI outputs are explanatory suggestions only. Verify all values, units, sample types and source documents. Do not use this prototype to approve discharges, design treatment systems, certify regulatory compliance or declare reclaimed water safe. Operational use requires qualified technical review and applicable approvals.


## Evidence folder
- `evidence/system_workflow_diagram.png`: project workflow diagram.
- `evidence/dashboard_visual_preview.png`: dashboard visual preview built from the project data and charts (not a browser screenshot).
- `evidence/workbook_sheet_preview_1.png` and `workbook_sheet_preview_3.png` onward: PDF-rendered workbook sheet previews.
- `evidence/workbook_pdf/AquaMatch_AI_Pilot_Database.pdf`: printable workbook preview.

AI prompt templates are included, but no external model response is claimed as tested. Add a genuine prompt-and-response capture only after running and verifying it.

