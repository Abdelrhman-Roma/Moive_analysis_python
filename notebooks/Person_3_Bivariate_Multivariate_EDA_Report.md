# Movie Ratings Prediction & Insights — Person 3 Report

## Bivariate & Multivariate Exploratory Data Analysis

**Contributor:** Basma Gamal  
**Dataset:** TMDB 5000 Movie Dataset (Kaggle)  
**Input:** `tmdb_movies_master_cleaned.csv` (shared master dataset from Person 1)  
**Deliverable:** `Person3_Bivariate_Multivariate_EDA.ipynb` (Section 5 of the master notebook) and the figures in `figures_person3/`

---

## 1. Role and Objective

Person 3 was responsible for exploring the relationships between the numeric movie variables, quantifying them, checking how outliers and third variables (confounders) change the picture, and stating clearly that every finding is an **association, not causation**.

Relationships required by the project brief:

1. Budget vs Revenue
2. Rating (`vote_average`) vs Vote count
3. Popularity vs Revenue
4. Runtime vs Rating
5. Correlation matrix / heatmap for the appropriate numeric features
6. Outlier and confounding effects
7. Association vs causation summary and limitations

## 2. Input Data

The analysis starts from the master dataset shared by Person 1, not from the raw files.

| Item | Value |
|---|---:|
| Rows | 4,803 |
| Columns (master) | 22 |
| Columns after adding `release_year` | 23 |

`release_year` was derived from `release_date` inside the notebook only, because Person 4 owns the official feature-engineering step. The notebook locates the CSV through a `DATA_FILE` setting (no hard-coded local path) and stops with a message if several candidate files exist, so the team must keep one approved master file.

## 3. Data Check Before Analysis

The shared dataset was checked before any plot.

| Variable | Non-null | Missing | Missing % | Min | Median | Max |
|---|---:|---:|---:|---:|---:|---:|
| `budget` | 3,766 | 1,037 | 21.6 | 1 | 23,000,000 | 380,000,000 |
| `revenue` | 3,376 | 1,427 | 29.7 | 5 | 51,751,840 | 2,787,965,087 |
| `runtime` | 4,766 | 37 | 0.8 | 14 | 104 | 338 |
| `popularity` | 4,803 | 0 | 0.0 | 0 | 12.92 | 875.58 |
| `vote_average` | 4,803 | 0 | 0.0 | 0 | 6.2 | 10 |
| `vote_count` | 4,803 | 0 | 0.0 | 0 | 235 | 13,752 |
| `release_year` | 4,802 | 1 | 0.0 | 1916 | 2005 | 2017 |

Issues found that affect the analysis:

- Movies with `vote_count = 0`: **62** (their `vote_average = 0` means "no rating", not a bad rating).
- Movies with `vote_count < 10`: **411**.
- Budgets below 1,000 USD: **32**. Revenues below 1,000 USD: **22**. These are almost certainly entry or unit errors (for example a budget of 30 USD).
- Status values: Released 4,795, Rumored 5, Post Production 3.

These were reported to Person 1 as items that were investigated but not given a cleaning decision. Person 3 handled them locally, as described in Section 4.

## 4. Analysis Variables and Subsets

### 4.1 Variables

| Variable | Used? | Reason |
|---|---|---|
| `budget`, `revenue` | Yes | Core financial variables; very right-skewed, so analysed on raw and log scale |
| `vote_average` | Yes | The rating |
| `vote_count` | Yes | Reliability of a rating and proxy for audience size |
| `popularity` | Yes | TMDB attention score |
| `runtime` | Yes | Film length |
| `release_year` | Yes | Needed to test time effects (budget inflation) as a possible confounder |
| `id` | No | Identifier only |
| Text and JSON columns | No | Not numeric; genre encoding belongs to Person 4 |
| `profit`, `ROI` | No | Not in the shared dataset yet, and derived directly from `budget` and `revenue`, which would make correlations circular |

### 4.2 Subsets (documented decisions)

| Subset | Definition | Rows | Excluded vs all |
|---|---|---:|---:|
| All movies | Whole master dataset | 4,803 | 0 |
| `fin` | `budget` and `revenue` both known | 3,229 | 1,574 |
| `fin_log` | `fin` with budget and revenue of at least 1,000 USD | 3,211 | 1,592 |
| `rated` | `vote_count` of at least 10 | 4,392 | 411 |

- **`fin`** is used for financial relationships. It is not a random sample, because movies with known financials tend to be larger, better-documented releases.
- **`fin_log`** removes 18 movies with implausible values and is used only where a log transform is needed. Conclusions are the same with or without it.
- **`rated`** uses a threshold of 10 votes because a rating built on fewer votes is too unreliable. The threshold is a judgement call, so results without it are also reported.
- **Rating rule in the heatmaps:** `vote_average` is set to missing for movies with fewer than 10 votes before the correlation matrices are computed, so a "no rating" zero is never treated as a real rating. This keeps the heatmaps consistent with the `rated` rule used elsewhere.

No movie was deleted from the dataset. Every subset is a filtered view, and the number of excluded rows is printed in the notebook.

## 5. Bivariate Analyses

### 5.1 Budget vs Revenue

| Scale | Subset | n | Pearson r | Spearman rho |
|---|---|---:|---:|---:|
| Raw | `fin` | 3,229 | 0.71 | 0.68 |
| Log10 | `fin_log` | 3,211 | 0.62 | 0.67 |

- Log-log fit: log10(revenue) = 1.68 + 0.81 × log10(budget), R² = 0.39.
- Movies whose revenue is below their budget: **24.4%**.

**Findings:**

- Strong positive association. A slope of about 0.8 means revenue grows less than proportionally with budget (an extra 10% of budget goes with roughly 8% more revenue on average).
- The scatter around the line is wide. Many big-budget films earn less than they cost, and some small films earn many times their budget.
- This is an association. Studios also give bigger budgets to projects they already expect to succeed (reverse causality and selection), so "spending more causes more revenue" cannot be concluded.

### 5.2 Rating vs Vote count

| Subset | n | Pearson r | Spearman rho |
|---|---:|---:|---:|
| `vote_count` > 0 | 4,741 | 0.34 | 0.36 |
| `rated` (10 or more votes) | 4,392 | 0.35 | 0.34 |
| `rated`, against log10(votes) | 4,392 | 0.37 | 0.34 |

Mean rating by vote-count group (`rated` subset):

| Vote-count group | Movies | Mean rating | Std |
|---|---:|---:|---:|
| 10–50 | 753 | 5.80 | 1.01 |
| 51–100 | 489 | 6.05 | 0.84 |
| 101–500 | 1,540 | 6.10 | 0.83 |
| 501–1,000 | 689 | 6.37 | 0.73 |
| 1,001–5,000 | 837 | 6.70 | 0.73 |
| 5,000+ | 84 | 7.43 | 0.59 |

The group counts add up to 4,392, the size of `rated` (checked by an assertion in the notebook).

**Findings:**

- Moderate positive association. Mean rating rises from about 5.8 to about 7.4 as vote count grows.
- The spread shrinks as votes increase (SD about 1.0 down to about 0.6): low-vote ratings are noisy, high-vote ratings are stable.
- The direction of any causal link is unclear (well-liked films may attract more votes, or widely seen films are rated by a broader audience). A rating should be read together with its vote count.

### 5.3 Popularity vs Revenue

| Scale | Subset | n | Pearson r | Spearman rho |
|---|---|---:|---:|---:|
| Raw | `fin` | 3,229 | 0.60 | 0.70 |
| Log10 | `fin_log` | 3,211 | 0.65 | 0.70 |
| Popularity vs Vote count | All movies | 4,803 | 0.78 | 0.96 |

**Findings:**

- Strong association (Spearman about 0.70). Spearman is the better summary here because a few extreme popularity values pull Pearson down.
- Popularity tracks vote count almost perfectly (Spearman 0.96), so it is largely a measure of audience size. Section 7.2 shows that, once vote count is held constant, popularity has almost no association with revenue left.
- The TMDB popularity score reflects recent site activity, not necessarily activity at release.

### 5.4 Runtime vs Rating

| Subset | n | Pearson r | Spearman rho |
|---|---:|---:|---:|
| `rated` | 4,386 | 0.39 | 0.40 |
| All movies | 4,766 | 0.34 | 0.39 |

| Runtime group (minutes) | Movies | Mean rating | Median rating |
|---|---:|---:|---:|
| 80 or less | 82 | 6.00 | 6.05 |
| 81–90 | 605 | 5.73 | 5.80 |
| 91–100 | 1,106 | 5.95 | 6.00 |
| 101–110 | 947 | 6.20 | 6.20 |
| 111–120 | 683 | 6.42 | 6.40 |
| 121–140 | 687 | 6.66 | 6.70 |
| Over 140 | 276 | 7.06 | 7.10 |

**Findings:**

- Moderate positive association. Films over 140 minutes average about 7.1, films under 100 minutes about 5.7–6.0.
- The pattern is not perfectly linear (81–90 minutes is slightly below the shortest group), and runtime explains only a small part of the rating variation.
- Runtime very likely does not cause higher ratings. Longer films are often big-budget dramas or epics with more resources and more committed audiences.

## 6. Correlation Matrices and Heatmaps

Three matrices were computed on `budget`, `revenue`, `runtime`, `popularity`, `vote_average`, `vote_count` and `release_year`:

1. Pearson on raw values (sensitive to skew and outliers).
2. Spearman rank correlation (robust to outliers and skew).
3. Pearson with the skewed variables log-transformed.

Pairwise deletion is used, so the number of movies differs between cells. The rating rule from Section 4.2 is applied.

### Strongest pairs (Spearman)

| Variable 1 | Variable 2 | Spearman rho |
|---|---|---:|
| `vote_count` | `popularity` | 0.96 |
| `vote_count` | `revenue` | 0.75 |
| `popularity` | `revenue` | 0.71 |
| `revenue` | `budget` | 0.68 |
| `vote_count` | `budget` | 0.53 |
| `popularity` | `budget` | 0.51 |
| `vote_average` | `runtime` | 0.40 |
| `vote_count` | `vote_average` | 0.34 |

### Rating row of the matrices (rating rule applied)

| Variable | Pearson (raw) | Spearman | Pearson (log) |
|---|---:|---:|---:|
| `budget` | -0.02 | -0.11 | -0.09 |
| `revenue` | 0.18 | 0.11 | 0.13 |
| `runtime` | 0.39 | 0.40 | 0.39 |
| `popularity` | 0.28 | 0.32 | 0.33 |
| `vote_count` | 0.35 | 0.34 | 0.37 |
| `release_year` | -0.21 | -0.16 | -0.21 |

### Effect of the rating rule (Spearman, rating row)

| Variable | All movies (incl. zero ratings) | `rated` only | Difference |
|---|---:|---:|---:|
| `budget` | -0.07 | -0.11 | -0.04 |
| `revenue` | 0.12 | 0.11 | -0.01 |
| `runtime` | 0.39 | 0.40 | 0.01 |
| `popularity` | 0.36 | 0.32 | -0.04 |
| `vote_count` | 0.38 | 0.34 | -0.04 |
| `release_year` | -0.17 | -0.16 | 0.01 |

**Findings:**

- `popularity`, `vote_count` and `revenue` (and, less tightly, `budget`) form one connected group that largely measures audience size. They are **redundant with each other**, which matters for feature selection (Person 5) and PCA (Person 8).
- Rating is only weakly or moderately related to everything else. It has almost no relationship with `budget`, a weak one with `revenue`, and moderate ones with `runtime` (about 0.4) and `vote_count` / `popularity` (about 0.3–0.4). Money and rating are largely separate stories.
- Release year has a small negative correlation with rating (about -0.2): older films still in the database tend to be remembered classics (a survivorship effect).
- The rating rule changes any rating correlation by at most 0.04, so conclusions do not depend on it.
- Log-transforming brings Pearson closer to Spearman for the skewed variables (for example popularity vs vote count: 0.78 raw, 0.92 log, 0.96 Spearman). Budget vs revenue is the exception, because a few films with huge budgets and revenues pull the raw correlation up (0.71 raw, 0.62 log).

## 7. Outliers and Confounding

### 7.1 Outliers (1.5 × IQR rule)

| Variable | n | Outliers | Outlier % | Skewness |
|---|---:|---:|---:|---:|
| `budget` | 3,766 | 245 | 6.5 | 2.22 |
| `revenue` | 3,376 | 299 | 8.9 | 3.89 |
| `runtime` | 4,766 | 147 | 3.1 | 1.82 |
| `popularity` | 4,803 | 275 | 5.7 | 9.72 |
| `vote_count` | 4,803 | 504 | 10.5 | 3.82 |
| `vote_average` | 4,803 | 156 | 3.2 | -1.96 |

Sensitivity of the Budget vs Revenue correlation:

| Scenario | n | Pearson r | Spearman rho |
|---|---:|---:|---:|
| All films (`fin`) | 3,229 | 0.705 | 0.679 |
| Without top 1% revenue | 3,196 | 0.685 | 0.669 |
| Without top 1% revenue and budget | 3,181 | 0.671 | 0.665 |
| Log scale, values of at least 1,000 USD (`fin_log`) | 3,211 | 0.624 | 0.675 |

**Findings:** The money variables are very right-skewed, and most outliers are real blockbusters rather than errors, so they were kept and handled with log transforms or rank statistics. The budget-revenue correlation stays stable (about 0.67–0.71) without the most extreme films. Only the budgets and revenues below 1,000 USD look like real data-quality problems, and they were excluded from the log analyses only.

### 7.2 Confounding (partial correlations on the log scale)

A confounder is a third variable that influences both variables in a pair and can create, inflate or hide an apparent relationship.

| Relationship | Controlling for | Correlation |
|---|---|---:|
| log budget vs log revenue | none | 0.62 |
| log budget vs log revenue | release year | 0.63 |
| log budget vs log revenue | vote count + popularity | 0.48 |
| log popularity vs log revenue | none | 0.65 |
| log popularity vs log revenue | log budget | 0.54 |
| log popularity vs log revenue | log vote count | 0.01 |
| log popularity vs log revenue | log budget + vote count + year | -0.02 |

Language check:

| Group | n | Median budget (M USD) | Median revenue (M USD) | r (log budget vs log revenue) |
|---|---:|---:|---:|---:|
| English | 3,086 | 27.0 | 58.40 | 0.62 |
| Non-English | 125 | 8.9 | 17.51 | 0.48 |

Median budget and revenue by decade (million USD, not inflation-adjusted):

| Decade | Movies | Median budget | Median revenue |
|---|---:|---:|---:|
| 1960 | 59 | 3.6 | 14.5 |
| 1970 | 80 | 5.2 | 34.9 |
| 1980 | 204 | 13.9 | 38.6 |
| 1990 | 535 | 30.0 | 51.4 |
| 2000 | 1,327 | 30.0 | 57.6 |
| 2010 | 945 | 30.0 | 74.6 |

**Findings:**

- **Release year:** budgets and revenues rise over time, but controlling for year leaves the budget-revenue correlation essentially unchanged (0.62 to 0.63). Time does not explain the link.
- **Audience size:** vote count is a strong confounder. The popularity-revenue correlation falls from 0.65 to about 0.01 once vote count is held constant. Popularity is best read as a proxy for audience size, not an independent driver of revenue.
- **Budget** keeps its link with revenue after controlling for vote count and popularity (0.48), though it weakens from 0.62.
- **Language:** English-language films are about 96% of the sample. The budget-revenue correlation is positive in both groups (0.62 English, 0.48 non-English based on only 125 films), so the pooled result is not simply an artefact of mixing languages, but the sample is heavily English-weighted.
- Only three confounders and only linear adjustments were checked. Genre, studio, franchise, release season and marketing spend are other plausible ones that cannot be controlled with this data.

## 8. Summary Table

| Relationship | Subset / scale | n | Pearson r | Spearman rho |
|---|---|---:|---:|---:|
| Budget vs Revenue | `fin`, raw | 3,229 | 0.71 | 0.68 |
| Budget vs Revenue (log10) | `fin_log` | 3,211 | 0.62 | 0.67 |
| Rating vs Vote count | `vote_count` > 0 | 4,741 | 0.34 | 0.36 |
| Rating vs Vote count | `rated` | 4,392 | 0.35 | 0.34 |
| Rating vs log10(Vote count) | `rated` | 4,392 | 0.37 | 0.34 |
| Popularity vs Revenue | `fin`, raw | 3,229 | 0.60 | 0.70 |
| Popularity vs Revenue (log10) | `fin_log` | 3,211 | 0.65 | 0.70 |
| Popularity vs Vote count | All movies | 4,803 | 0.78 | 0.96 |
| Runtime vs Rating | `rated` | 4,386 | 0.39 | 0.40 |
| Runtime vs Rating | All movies | 4,766 | 0.34 | 0.39 |

All Spearman p-values are below 0.001. They are not emphasised, because with several thousand films almost any correlation is statistically significant, and the size of the correlation matters more.

## 9. Association vs Causation

| Relationship | Strength | What can be said | What cannot be said |
|---|---|---|---|
| Budget ↔ Revenue | Strong (r about 0.7; log-log slope about 0.8) | Bigger-budget films tend to earn more, with large variability; about a quarter earned less than their budget | That spending more causes higher revenue |
| Rating ↔ Vote count | Moderate (r about 0.35) | Films with more votes tend to have higher and more stable ratings | That popularity improves quality, or that quality creates votes |
| Popularity ↔ Revenue | Strong (rho about 0.70) | Popular films earn more | That popularity drives revenue; it mostly reflects audience size |
| Runtime ↔ Rating | Moderate (r about 0.39) | Longer films tend to be rated higher | That making a film longer improves its rating |
| Budget ↔ Rating | Negligible (r about -0.02; rho about -0.11) | Money alone says little about how well a film is rated | That budget is irrelevant to quality in every case |

## 10. Limitations

- **Missing financials:** about a quarter of films have no usable budget or revenue and are probably not missing at random. Financial conclusions apply only to films with reported figures.
- **Not inflation-adjusted:** budget and revenue are nominal dollars across 1916–2017, so cross-era comparisons are rough.
- **Noisy ratings for low-vote films:** a threshold of 10 votes was used, and `popularity` is a current-activity score, not a fixed property of the film at release.
- **Linear and monotonic measures only:** non-linear or group-specific patterns (for example by genre) can be missed. Genre effects belong to Persons 4, 6 and 7.
- **Observational data:** no analysis here can establish causation. Unmeasured confounders (genre, franchise, marketing, studio, release season) may drive several of these links.
- **Interpretation text is written by hand:** if the shared dataset changes, the tables and figures update automatically but the written numbers in the interpretations must be rechecked.

## 11. Figures Produced

Saved to `figures_person3/` for the final presentation:

| File | Content |
|---|---|
| `02_budget_vs_revenue.png` | Raw and log-log scatter with fitted line and break-even line |
| `03_rating_vs_vote_count.png` | Scatter and mean rating by vote-count group |
| `04_popularity_vs_revenue.png` | Popularity vs revenue and popularity vs vote count |
| `05_runtime_vs_rating.png` | Scatter with group means and boxplots by runtime group |
| `06_correlation_heatmaps.png` | Pearson, Spearman and log-Pearson heatmaps |
| `07a_outlier_boxplots.png` | Revenue and budget boxplots |
| `07b_confounding_year.png` | Budget vs revenue coloured by year, and medians by decade |

## 12. Scope of Person 3's Work

Person 3 completed the relationship analysis between numeric variables, correlation matrices, outlier and confounding checks, and the association-vs-causation summary.

The following were **not** part of this deliverable:

- Univariate distributions (Person 2).
- Genre parsing and encoding, profit, ROI and month features (Person 4).
- Feature selection (Person 5).
- Probability analysis (Person 6).
- Hypothesis testing (Person 7).
- PCA and the final presentation (Person 8).

## 13. Summary

Person 3 analysed the relationships between budget, revenue, rating, vote count, popularity, runtime and release year on the shared master dataset of 4,803 movies. Budget and revenue are strongly associated, popularity is largely a proxy for audience size, rating is moderately related to vote count and runtime and almost unrelated to budget, and none of these associations can be read as causation.

**Final result:** a 31-cell notebook with seven saved figures, documented subset decisions, and outlier and confounding checks.
