# AquaMatch AI — Methodology and data dictionary

## Purpose
AquaMatch AI is a low-cost, AI-assisted information-screening prototype for industrial wastewater treatment-facility discovery and treated-water reuse planning. It is not a treatment plant, a certified compliance engine, or a validated machine-learning model.

## Pilot geography
Bommasandra–Jigani industrial corridor and nearby Bengaluru references.

## Data categories
1. Local environmental samples: three KSPCB records from drains/lake inlet. Use only for exploratory local environmental profiling and dashboard demonstration.
2. Industry leads: twelve organisations listed as possible data-collection contacts. A lead is not proof of current wastewater generation, an ETP/CETP connection, or a measured effluent profile.
3. CETP capacity references: two entries sourced to Karnataka Economic Survey 2024–25. The operational capacity figures are historical/survey-period context, not real-time spare capacity.
4. Factory data template: intentionally blank until authorised, dated factory lab reports are obtained.
5. Treatment performance template: intentionally blank until paired influent/effluent readings, process technology, flow and operating conditions are obtained.
6. Reuse requirements template: intentionally blank until an actual buyer supplies written demand and quality requirements.

## Exploratory findings
For the three environmental records only:
- pH: 6.5 to 7.3
- BOD: 56 to 203 mg/L
- COD: 227 to 517 mg/L
- TDS: 1,060 to 2,904 mg/L
- Turbidity: 26.6 to 300 NTU
These ranges describe only the three sampled environmental locations and dates. They cannot be generalised to all factories or to current conditions.

## Screening workflow
1. Input: factory-specific laboratory data with sample date, source, sampling point, units and flow.
2. Validation: check completeness, plausible units, duplicates and sample classification.
3. Facility screening: compare against a facility's documented accepted sector, inlet limits, pretreatment rules, technology and available capacity.
4. AI explanation: use a structured prompt to explain the comparison and list unknowns.
5. Reuse screening: compare treated-water quality with a buyer's written requirements and intended use.
6. Human verification: facility operator and qualified water/environment professional review.
7. Output: preliminary result with evidence status; no confirmed match if essential evidence is absent.

## Why no ML model is claimed
The current pilot does not contain labelled factory-specific input/output pairs. A treatment recommendation model needs paired influent/effluent observations, technology, flow, operating conditions, dates and verified outcomes. Three drain/lake-inlet records are not suitable training data for such a model.

## Data dictionary
- pH: dimensionless measure of acidity/alkalinity.
- BOD_mg_L: biochemical oxygen demand, mg/L.
- COD_mg_L: chemical oxygen demand, mg/L.
- TDS_mg_L: total dissolved solids, mg/L.
- TSS_mg_L: total suspended solids, mg/L; not available in the three local sample records.
- Turbidity_NTU: turbidity in nephelometric turbidity units.
- Conductivity_uS_cm: electrical conductivity, microsiemens/cm.
- KLD: kilolitres per day.
- Verification_Status: whether source, current status and operational claims have been independently confirmed.

## Limitations
- Only three local environmental records are included.
- Records date from 2022 and do not represent current monitoring.
- No factory-specific wastewater readings are included.
- No paired treatment inlet/outlet results are included.
- Current CETP operation, spare capacity and acceptance criteria require direct confirmation.
- Buyer-side demand and written reuse specifications are unavailable.
- The dashboard is a demonstration and should not be used for operational decisions.
