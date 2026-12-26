Worldwide, 84% of babies got a first measles dose in 2025, the same as in 2010. The share of children vaccinated against measles, diphtheria and 11 other diseases in 195 countries, every year since 2000 for the long-standing vaccines and from later years for newer ones. From the WHO and UNICEF estimates of national immunization coverage (WUENIC).

Updated annually: WHO and UNICEF publish a new round each July, and the data are checked monthly (see Upkeep).

## What stands out

- **Fifteen years without progress on measles.** Global coverage of the first measles dose rose from 71% in 2000 to 84% in 2010 and has stayed between 81% and 86% since; it was 84% in 2025. Measles needs about 95% coverage with two doses to stop outbreaks.
- **The second dose has caught up a lot**: 77% in 2025, against 41% in 2010.
- **Newer vaccines are spreading fast.** Pneumococcal vaccine (PCV3) reached 71% of the world's children in 2025, against 10% in 2010; HPV vaccination of girls reached 33%, against 4%.
- **DTP3, the usual benchmark**, was 85% worldwide in 2025.

## Data

### data/vaccination-coverage.csv

One row per vaccine, area and year, 2000-2025 (51,922 rows): `vaccine` (short name), `area_type` (country, WHO region, income group or world), `area_code`, `area_name`, `who_region`, `year` and `coverage_pct`.

Vaccines: DTP1 and DTP3 (diphtheria, tetanus and pertussis, first and third doses), MCV1 and MCV2 (measles, first and second doses), BCG (tuberculosis), HepB3 (hepatitis B), Hib3 (Haemophilus influenzae type b), IPV1 and IPVC (inactivated polio, first and completed doses), PCV3 (pneumococcal), RotaC (rotavirus), HPV (human papillomavirus, girls aged 9-14), YFV (yellow fever, in countries at risk) and MenA (meningococcal A, in the African meningitis belt).

Six series start later than 2000: RotaC in 2006, PCV3 in 2008, HPV in 2010, IPV1 in 2015, MenA in 2016 and IPVC in 2021. Not every vaccine is used everywhere: BCG covers 164 countries, HPV 162, yellow fever 46 (countries at risk) and meningitis A 26 (the African meningitis belt).

Every record WHO publishes is included, with values unchanged; 1,257 records that WHO publishes without a value have an empty cell. Coverage is the share of the target group, usually children under one year old, and for some vaccines the age the country recommends.

## Caveats

- **Estimates, not counts.** WUENIC combines government reports, surveys and expert review; WHO and UNICEF revise the whole series each year, so figures can change for past years.
- **Regional and income-group figures** are WHO and UNICEF's own aggregates, weighted by the number of children.

## Source and licence

Source: WHO and UNICEF estimates of national immunization coverage (WUENIC), from the WHO Global Health Observatory OData API (https://ghoapi.azureedge.net/api/), indicators WHS8_110, MCV2, VACCINECOVERAGE_DTP1, WHS4_100, WHS4_543, WHS4_117, WHS4_129, VACCINECOVERAGE_IPV1, WHS4_544, PCV3, ROTAC, SDGHPVRECEIVED, VACCINECOVERAGE_YFV and VACCINECOVERAGE_MENA_C, retrieved 19 December 2026. `archive/sources.json` records the URLs, sizes and sha256; the raw responses (26 MB) are not stored here.

Terms: WHO's Datasets Terms and Conditions (https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions, archived in `archive/who-data-terms.html`) grant "the royalty-free, worldwide, non-exclusive right to use, reproduce, extract, download, copy, distribute, display or include the Datasets and data contained therein in other products for public health purposes", with attribution to WHO and the countries that provided the data. Only minimal alteration is allowed: this copy keeps every record and value, drops WHO's bookkeeping fields (record ids, update dates), adds area names from WHO's own lists and uses short vaccine names; the data may not be used to promote a commercial enterprise or to suggest WHO endorsement.

Please cite: WHO and UNICEF, WHO/UNICEF Estimates of National Immunization Coverage (WUENIC), 2025 revision (released July 2026), accessed 19 December 2026; data provided by WHO member states. WHO does not endorse this copy.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the 14 indicators on the 20th of each month and rebuilds `data/`. New figures appear once a year, when WHO and UNICEF publish a new round. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
