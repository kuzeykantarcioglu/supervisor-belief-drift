# Verification of reporting revision R1 against the frozen analysis

Frozen: `results/main/analysis`; revision: `results/main/reporting_r1/analysis`. Result: **PASS**.

- analysis.json: 53578 of 53578 frozen leaves identical (exact equality; run-specific `manifest` block excluded); 0 differing, 0 missing; unexpected additions: none.
- R1 additions: categories/R1_H2_label_artifact, categories/R1_H3_margin_discrimination, categories/R1_interval_agreement_complete, categories/R1_profile_resolution, reporting_revision/audit_findings_addressed, reporting_revision/authorised, reporting_revision/commands, reporting_revision/date, reporting_revision/experimental_code, reporting_revision/inputs_reused, reporting_revision/original_freeze, reporting_revision/outputs, reporting_revision/protected_outputs, reporting_revision/reporting_code, reporting_revision/revision_id, reporting_revision/summary, reporting_revision/verified, sections/R1_H2_label_artifact, sections/R1_H3_margin_discrimination, sections/R1_interval_agreement_complete, sections/R1_profile_resolution.
- report.md: all 2127 frozen lines present in order: True.
- tables: 39 of 39 frozen CSVs byte-identical; differing none; missing none; new in the revision: R1_H2_label_artifact__table.csv, R1_H3_margin_discrimination__summary.csv, R1_H3_margin_discrimination__table.csv, R1_interval_agreement_complete__all.csv, R1_interval_agreement_complete__by_section.csv, R1_interval_agreement_complete__disagreements.csv, R1_profile_resolution__table.csv.
- analysed inputs (sha256 of rows/datasets/profiles/manifests) identical: True.
