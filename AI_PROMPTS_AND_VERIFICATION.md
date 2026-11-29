# Reusable AI prompts and verification log

## Prompt 1 — Lab report extraction
You are assisting with wastewater data organisation, not certifying compliance. Extract only the values explicitly present in the supplied laboratory report. Return a table with parameter, value, unit, sampling date, sampling point, sample type, and whether the value is missing. Do not infer missing values. Distinguish factory influent, treated effluent, drain, lake inlet and surface-water samples. If the sample type is unclear, mark it UNKNOWN.

## Prompt 2 — Evidence-based screening
Using only the supplied wastewater record and the facility's documented acceptance criteria, compare each parameter. Show: (a) observed value and unit, (b) facility limit and source, (c) pass/fail/not assessable. Do not invent facility limits or technology. If facility acceptance criteria, available capacity, or sample provenance are missing, state that no confirmed match can be made.

## Prompt 3 — Treatment data quality check
Review the supplied paired influent and effluent records. Check whether both values have matching units, dates, sampling points and treatment stages. Calculate percentage reduction only where both values are valid and the parameter is appropriate. List missing operating conditions. Do not infer treatment performance from unpaired samples.

## Prompt 4 — Treated-water reuse screening
Compare the treated-water laboratory report only with the buyer's written specification and intended use. Return compliant / not compliant / not assessable for each parameter. Do not call water safe for drinking or irrigation unless the relevant standards and approvals are supplied. Flag disinfection, pathogen, metals, salinity and process-specific risks where relevant.

## Prompt 5 — Plain-language summary
Summarise the evidence in 5 bullet points for a non-technical reader. Separate verified facts, calculations, assumptions and unknowns. End with the next documents or confirmations required. Do not state that a factory, CETP or buyer has been matched unless all required evidence is present.

## Verification log template
| Date | Tool | Prompt ID | Output claim | Source checked | Result | Correction / action |
|---|---|---|---|---|---|---|
| To be completed by project presenter | ChatGPT / Gemini | P1–P5 | Record exact claim | Workbook / source URL | Verified / corrected / unsupported | Note action |

Important: prompts are provided as reproducible templates. Do not claim that a particular model response was tested unless you actually run it and retain the output.
