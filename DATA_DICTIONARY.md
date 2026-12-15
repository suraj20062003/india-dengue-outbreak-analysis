# Data dictionary

| Column | Meaning |
|---|---|
| state_ut | State or Union Territory name as standardized for this project |
| year | Calendar year represented by the source table |
| cases | Reported dengue cases |
| deaths | Reported dengue deaths |
| source_status | Reporting/provisional status annotation |
| case_fatality_rate_pct | Derived: deaths / cases × 100; blank if cases are zero or unavailable |

The raw CSV does not contain derived fields. The processed CSV adds `case_fatality_rate_pct`.
