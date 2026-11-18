# Reproducing data in "Whole-body biomechanical and lifestyle predictors of pediatric musculoskeletal pain: a multi-center cross-sectional study" with a random number generator

**Summary**

- All **6,600 cells** of the supplementary spreadsheet `Table_1.xlsx` (550 children × 12 columns) equal the output of one seeded NumPy program: `np.random.seed(42)`, then the 12 columns in sheet order, 550 draws each.
- Ten columns are `np.random.normal(mean, sd, 550)` rounded to the printed decimals; `Sex` and `Pain_Status` are 550 uniform draws each, compared with a threshold (0.5055 and 0.2836).
- The paper presents these values as measurements of 550 children in clinics ("550 of 683 consecutively screened children"); it does not mention simulation or random generation.
- The means and SDs in the paper's Table 1 equal the parameters of the generator calls (e.g. 11.45 ± 2.01), not the sheet's own mean and SD (11.42 ± 1.96). The thresholds are the paper's percentages: 50.55 % male and 28.36 % with pain.
- The sheet has 273 males and 174 children with pain, not the 278 and 156 reported. Table 4's pain-versus-no-pain differences are absent from the sheet (0 of 8 variables significant).

## Paper

Saleh M. Kardm, Abdulmohsen Saeed Kardm, Ziad Ahmed Alanazi, Tariq Abdullah Aldugman, Ravi Shankar Reddy, Ajay Prashad Gautam, Turki Ahmed Alqahtani. "Whole-body biomechanical and lifestyle predictors of pediatric musculoskeletal pain: a multi-center cross-sectional study". *Frontiers in Public Health* 14, article 1689311 (2026).
DOI: [10.3389/fpubh.2026.1689311](https://doi.org/10.3389/fpubh.2026.1689311) · Europe PMC: [PMC13006610](https://europepmc.org/article/PMC/PMC13006610)

## Dataset

`Table_1.xlsx` (sheet `Sheet1`, 550 rows, 12 columns) is the paper's supplementary file; `Table_1.csv` is its transcription (column `row` = spreadsheet row). The data availability statement says: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary material."

What the paper says the data are (Methods, Abstract): "A cross-sectional study was conducted across multiple pediatric physiotherapy and orthopedic outpatient clinics in Saudi Arabia, involving 550 of 683 consecutively screened children (mean age: 11.45 ± 2.01 years; 50.55% male)." Section 2.2 (Participants): "A total of 683 children were screened, and 550 met inclusion criteria and were enrolled." Table 1 is captioned "Participant characteristics." and lists "Sex (Male) 278 (50.55%)"; Table 2 lists "1-month prevalence of activity-limiting pain 156 (28.36%)".

## Finding

```python
import numpy as np
np.random.seed(42)                                   # RandomState(42), seeded once
age   = np.random.normal(11.45, 2.01, 550)           # Age
sex   = np.where(np.random.random_sample(550) < 0.5055, "Male", "Female")
bmi   = np.random.normal(19.82, 3.45, 550)           # BMI
grade = np.random.normal(5.6, 1.3, 550)              # School_Grade (1 decimal)
screen = np.random.normal(3.72, 1.48, 550)           # Screen_Time_hrs_day
activity = np.random.normal(4.93, 2.15, 550)         # Physical_Activity_hrs_week
backpack = np.random.normal(12.23, 3.41, 550)        # Backpack_Load_pct
beighton = np.clip(np.round(np.random.normal(3.12, 2.35, 550)), 0, 9)   # Beighton_Score
fpi   = np.random.normal(5.34, 2.02, 550)            # FPI_6
yb    = np.random.normal(83.45, 10.87, 550)          # Y_Balance_cm
force = np.random.normal(142.68, 29.44, 550)         # Lower_Limb_Strength_N
pain  = np.where(np.random.random_sample(550) < 0.2836, "Yes", "No")
```

- Every numeric column except `School_Grade` is printed to two decimals, `School_Grade` to one, `Beighton_Score` as an integer. Each equals the draw rounded to that precision.
- Only `Beighton_Score` is clipped (to 0–9: 44 draws below −0.5 became 0, 2 above 9.5 became 9). `Screen_Time_hrs_day` (3 values), `Physical_Activity_hrs_week` (6) and `FPI_6` (5) contain negative values.
- The stream is consecutive: each column starts where the previous one ended, with no gaps and no reseeding. The `Sex` threshold is the paper's "50.55% male"; the `Pain_Status` threshold is its "28.36%".
- The parameters are those printed in Table 1 (mean ± SD), e.g. `Beighton score (0–9) 3.12 ± 2.35`.
- The paper does not say the values were simulated or generated.

Run `python replay.py`; it prints `6600 of 6600 cells reproduced at the printed precision.` and writes `compare.csv`.

## Published vs generated values

Published and generated (rounded as printed) for ten of the 12 columns; `School_Grade` and `Y_Balance_cm` are in `compare.csv`, which holds all 550 rows with unrounded generated values and differences.

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2">Age</th><th colspan="2">Sex</th><th colspan="2">BMI</th><th colspan="2">Screen_Time_hrs_day</th><th colspan="2">Physical_Activity_hrs_week</th><th colspan="2">Backpack_Load_pct</th><th colspan="2">Beighton_Score</th><th colspan="2">FPI_6</th><th colspan="2">Lower_Limb_Strength_N</th><th colspan="2">Pain_Status</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>12.45</td><td>12.45</td><td>Female</td><td>Female</td><td>22.53</td><td>22.53</td><td>3.72</td><td>3.72</td><td>5.57</td><td>5.57</td><td>15.57</td><td>15.57</td><td>5</td><td>5</td><td>9.57</td><td>9.57</td><td>125.42</td><td>125.42</td><td>No</td><td>No</td></tr>
<tr><td>3</td><td>11.17</td><td>11.17</td><td>Male</td><td>Male</td><td>21.29</td><td>21.29</td><td>4.61</td><td>4.61</td><td>5.93</td><td>5.93</td><td>14.01</td><td>14.01</td><td>1</td><td>1</td><td>2.29</td><td>2.29</td><td>124.43</td><td>124.43</td><td>Yes</td><td>Yes</td></tr>
<tr><td>4</td><td>12.75</td><td>12.75</td><td>Male</td><td>Male</td><td>16.48</td><td>16.48</td><td>1.58</td><td>1.58</td><td>5.35</td><td>5.35</td><td>8.47</td><td>8.47</td><td>0</td><td>0</td><td>7.68</td><td>7.68</td><td>115.93</td><td>115.93</td><td>No</td><td>No</td></tr>
<tr><td colspan="21">… 544 more rows in compare.csv …</td></tr>
<tr><td>549</td><td>11.04</td><td>11.04</td><td>Male</td><td>Male</td><td>25.14</td><td>25.14</td><td>4.75</td><td>4.75</td><td>3.85</td><td>3.85</td><td>15.88</td><td>15.88</td><td>1</td><td>1</td><td>6.95</td><td>6.95</td><td>147.59</td><td>147.59</td><td>Yes</td><td>Yes</td></tr>
<tr><td>550</td><td>12.2</td><td>12.20</td><td>Female</td><td>Female</td><td>18.13</td><td>18.13</td><td>3.06</td><td>3.06</td><td>7.03</td><td>7.03</td><td>8.14</td><td>8.14</td><td>3</td><td>3</td><td>7.21</td><td>7.21</td><td>177.45</td><td>177.45</td><td>No</td><td>No</td></tr>
<tr><td>551</td><td>10.24</td><td>10.24</td><td>Male</td><td>Male</td><td>15.96</td><td>15.96</td><td>3.01</td><td>3.01</td><td>6.04</td><td>6.04</td><td>4.33</td><td>4.33</td><td>4</td><td>4</td><td>3.22</td><td>3.22</td><td>154.55</td><td>154.55</td><td>Yes</td><td>Yes</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **One stream, 12 blocks.** Sex draws: the largest uniform among males is 0.5027 and the smallest among females 0.5059 (threshold 0.5055). Pain draws: the largest among "Yes" is 0.2825 and the smallest among "No" 0.2852 (threshold 0.2836).
2. **Table 1 equals the parameters.** All ten stated mean ± SD pairs equal the parameters of the generator calls. The sheet's own values differ, e.g. Age 11.415 ± 1.963 (stated 11.45 ± 2.01), Beighton 2.998 ± 2.078 (3.12 ± 2.35), Lower_Limb_Strength_N 139.81 ± 29.98 (142.68 ± 29.44).
3. **Sex.** The sheet has 273 males (49.64 %) and 277 females. Table 1 reports 278 (50.55 %).
4. **Pain.** The sheet has 174 "Yes" (31.64 %). Table 2 reports 156 (28.36 %). `u < 0.2836` gives 174 draws, the sheet's count.
5. **Denominators in the paper.** Table 2's percentages imply 278 males and 278 females (64/23.02 %, 92/33.09 %), i.e. 556 children for 550, and 535 in the two age bands (62/24.12 %, 94/33.81 %). In the sheet, 18 children are younger than 8 and 5 are 16 or older (the paper: "Eligible children were aged 8 to 15 years").
6. **Table 4 is not reproduced by the sheet.** Welch tests on the sheet between "Yes" and "No" give p = 0.865 (screen time), 0.217 (backpack), 0.958 (physical activity), 0.327 (Beighton), 0.211 (FPI-6), 0.797 (BMI), 0.844 (strength), 0.641 (Y-balance): none below 0.05. The paper reports p between 0.001 and 0.023 for all eight. Correlations of `Pain_Status` with the other columns lie between −0.053 and +0.042, as expected when it is drawn independently.
7. **Eligibility versus prevalence.** Section 2.2 says eligible children "reported musculoskeletal pain within the past month that limited participation in daily or physical activities", while Table 2 reports a 1-month prevalence of 28.36 % among the 550 enrolled.

## Not explained

- The sheet does not contain the data behind Tables 2–4 beyond `Pain_Status`: pain regions, intensity (NRS), functional-impact items and BMI categories. Whether those summaries were computed from other data is not testable here.
- Why the sheet's `Sex` and `Pain_Status` counts (273, 174) differ from the paper's (278, 156), and why its ages extend beyond 8–15, is not explained by anything in the paper.

## Open checks

- No earlier version (thesis, preprint, conference paper) of this study was searched for or found; none has been compared.
- The article PDF's Figures 1–3 were not compared with the sheet.
- The paper's data availability statement points to "repositories" and "accession number(s)"; none was located, and the sheet used here is the only data file.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

The paper shares authors (Ravi Shankar Reddy in every case; Saleh M. Kardm and others in some; King Khalid University appears in each article's text) with these papers, each with its own reproduction repository documenting a separate NumPy-generator match in that paper's supplementary data:

- [`Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway`](https://github.com/Metascience-Observatory-Reproductions/Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway): Kardm et al. (2025), Frontiers in Aging Neuroscience, doi:10.3389/fnagi.2025.1615399. Shared authors: Saleh M. Kardm, Abdulmohsen Saeed Kardm, Ziad Ahmed Alanazi, Ravi Shankar Reddy.
- [`J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy`](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy): Alqahtani et al. (2025), Journal of Orthopaedic Surgery and Research, doi:10.1186/s13018-025-06054-x. Shared authors: Turki Ahmed Alqahtani, Saleh M. Kardm, Ravi Shankar Reddy.
- [`Frontiers-in-Bioengineering-and-Biotechnology-2026-PMC13212489-10.3389--fbioe.2026.1762965-hop-tests`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Bioengineering-and-Biotechnology-2026-PMC13212489-10.3389--fbioe.2026.1762965-hop-tests): Alhefzi et al. (2026), Frontiers in Bioengineering and Biotechnology, doi:10.3389/fbioe.2026.1762965. Shared authors: Ravi Shankar Reddy, Saleh M. Kardm, Ajay Prashad Gautam.
- [`Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition): Alkhamis et al. (2025), Frontiers in Psychiatry, doi:10.3389/fpsyt.2025.1610894. Shared authors: Saleh M. Kardm, Ravi Shankar Reddy.
- [`Frontiers-in-Medicine-2026-PMC13079371-10.3389--fmed.2026.1743180-rotator-cuff-physical-therapy`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13079371-10.3389--fmed.2026.1743180-rotator-cuff-physical-therapy): Raizah et al. (2026), Frontiers in Medicine, doi:10.3389/fmed.2026.1743180. Shared authors: Ravi Shankar Reddy, Saleh M. Kardm.
- [`Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults): Reddy et al. (2024), Frontiers in Public Health, doi:10.3389/fpubh.2024.1415882. Shared authors: Ravi Shankar Reddy.
- [`PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data`](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data): Alkhamis et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0298625. Shared authors: Ravi Shankar Reddy.
- [`PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm`](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm): Reddy et al. (2024), PeerJ, doi:10.7717/peerj.17630. Shared authors: Ravi Shankar Reddy.
- [`Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception`](https://github.com/Metascience-Observatory-Reproductions/Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception): Kandakurti et al. (2025), Frontiers in Bioengineering and Biotechnology, doi:10.3389/fbioe.2025.1622679. Shared authors: Ravi Shankar Reddy.
- [`Frontiers-in-Aging-Neuroscience-2025-PMC12580282-10.3389--fnagi.2025.1656854-pain-balance-aging`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Aging-Neuroscience-2025-PMC12580282-10.3389--fnagi.2025.1656854-pain-balance-aging): Alshahrani et al. (2025), Frontiers in Aging Neuroscience, doi:10.3389/fnagi.2025.1656854. Shared authors: Ravi Shankar Reddy.
- [`Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism): Reddy et al. (2025), Frontiers in Neurology, doi:10.3389/fneur.2025.1601778. Shared authors: Ravi Shankar Reddy.
- [`Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance): Koura et al. (2025), Frontiers in Pediatrics, doi:10.3389/fped.2025.1595125. Shared authors: Ravi Shankar Reddy.
- [`Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics): Alshahrani et al. (2025), Frontiers in Public Health, doi:10.3389/fpubh.2025.1497079. Shared authors: Ravi Shankar Reddy.
- [`J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception`](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception): Alkhamis et al. (2025), Journal of Orthopaedic Surgery and Research, doi:10.1186/s13018-025-05572-y. Shared authors: Ravi Shankar Reddy.
- [`J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception`](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception): ALMohiza et al. (2025), Journal of Orthopaedic Surgery and Research, doi:10.1186/s13018-025-05683-6. Shared authors: Ravi Shankar Reddy.
- [`PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia`](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia): Anand et al. (2025), PLOS One, doi:10.1371/journal.pone.0323457. Shared authors: Ravi Shankar Reddy.
- [`PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain`](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain): Reddy et al. (2025), PeerJ, doi:10.7717/peerj.20372. Shared authors: Ravi Shankar Reddy.
- [`Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance): Alkhamis et al. (2026), Frontiers in Medicine, doi:10.3389/fmed.2026.1772639. Shared authors: Ravi Shankar Reddy.
- [`Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data): Koura et al. (2026), Frontiers in Medicine, doi:10.3389/fmed.2026.1760680. Shared authors: Ravi Shankar Reddy.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

## Technical notes

- The stream is NumPy's legacy `RandomState` (MT19937). `normal` uses the legacy polar (Marsaglia) method, consuming a variable number of 32-bit words per pair; `random_sample` uses two words per double. 550 normal draws leave no cached value, so the following `random_sample` block starts cleanly; the screen's "stream position" numbers (0, 980, 1530, …) count normal outputs, with the 550 `Sex` uniforms occupying about 430 of them (positions 550–979).
- `Beighton_Score` in `compare.csv` shows the rounded and clipped integer as the generated value, because the clip discards the unrounded draw. The screen's own fit for this column missed 12 values; the Table 1 figures 3.12 and 2.35 with the clip reproduce all 550. `Sex` and `Pain_Status` are compared as text (empty `_diff`).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(11.45, 2.01, 550)` | — | 0–549 | 550 of 550 |
| F1B2 | Table_1.xlsx [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(19.82, 3.45, 1530)` | — | 980–1529 | 550 of 550 |
| F1B3 | Table_1.xlsx [Sheet1], column 'School_Grade' | `np.random.seed(42)`, then `np.random.normal(5.6, 1.3, 2080)` | — | 1530–2079 | 550 of 550 |
| F1B4 | Table_1.xlsx [Sheet1], column 'Screen_Time_hrs_day' | `np.random.seed(42)`, then `np.random.normal(3.72, 1.48, 2630)` | — | 2080–2629 | 550 of 550 |
| F1B5 | Table_1.xlsx [Sheet1], column 'Physical_Activity_hrs_week' | `np.random.seed(42)`, then `np.random.normal(4.93, 2.15, 3180)` | — | 2630–3179 | 550 of 550 |
| F1B6 | Table_1.xlsx [Sheet1], column 'Backpack_Load_pct' | `np.random.seed(42)`, then `np.random.normal(12.23, 3.41, 3730)` | — | 3180–3729 | 550 of 550 |
| F1B7 | Table_1.xlsx [Sheet1], column 'FPI_6' | `np.random.seed(42)`, then `np.random.normal(5.34, 2.02, 4830)` | — | 4280–4829 | 550 of 550 |
| F1B8 | Table_1.xlsx [Sheet1], column 'Y_Balance_cm' | `np.random.seed(42)`, then `np.random.normal(83.45, 10.87, 5380)` | — | 4830–5379 | 550 of 550 |
| F1B9 | Table_1.xlsx [Sheet1], column 'Lower_Limb_Strength_N' | `np.random.seed(42)`, then `np.random.normal(142.68, 29.44, 5930)` | — | 5380–5929 | 550 of 550 |
| F1B10 | Table_1.xlsx [Sheet1], column 'Beighton_Score' | `np.random.seed(42)`, then `np.random.normal(3.13065179743368, 2.3257847002555208, 4280)` | — | 3730–4279 | 497 of 509 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Table_1.csv` | transcription of `Table_1.xlsx` [Sheet1], 550 rows, the paper's column names, plus `row` (spreadsheet row) |
| `replay.py` | regenerates all 6,600 cells with NumPy only, writes `compare.csv`, exits non-zero on a mismatch |
| `compare.csv` | published, generated and difference for every cell |
| `checks.py` | the supporting observations above (needs SciPy) |
| `requirements.txt` | `numpy`, `scipy`, `pandas` |
| `sources/` | the downloaded supplementary workbook (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was received for this work and/or its publication. Deanship of Research and Graduate Studies at King Khalid University for funding this work through the Large Research Project under grant number RGP. 2/336/46."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
