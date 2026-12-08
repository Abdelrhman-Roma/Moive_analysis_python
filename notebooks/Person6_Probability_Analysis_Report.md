# Probability Analysis Report

**Project:** Movie Ratings Prediction & Insights
**Section:** 8. Probability Analysis
**Owner:** Person 6
**Notebook:** `Person6_Probability_Analysis.ipynb`
**Dataset:** `data/processed/tmdb_movies_feature_engineered.csv` (4,803 films, 47 columns)
**Tools:** Python, pandas, NumPy, SciPy, Matplotlib, Seaborn

---

## 1. Objective

Estimate how likely a film is to be highly rated or high-earning, and how those probabilities change by genre and budget group.

## 2. Definitions and thresholds

| Term | Definition | Reason |
|---|---|---|
| High Rating | `vote_average >= 7.0` | Round cut-off near the 80th percentile |
| High Revenue | `revenue >= $100M` | Common blockbuster benchmark, near the 66th percentile |
| Genre indicators | `genre_*` columns from Person 4 | A film can belong to several genres |
| Budget group | Low (< $10M), Medium ($10M to < $50M), High (>= $50M) | Person 4 definition |
| Minimum group size | 30 films | Smaller groups give unstable probabilities |

## 3. Methodology

- Only released films are used (8 unreleased films removed).
- Rating base: `vote_count >= 10` (4,390 films; 405 released films removed).
- Revenue base: `revenue >= $1,000` (3,353 films; 1,442 removed).
- Films valid for both outcomes: 3,298.
- Budget-group results drop films without a budget group (763 from the rating base, 143 from the revenue base).
- Conditional probability = high-outcome films in the group / films in the group, with 95% Wilson confidence intervals.
- Lift = conditional probability / overall probability.
- Independence checked with a chi-square test and Cramer's V.
- Thresholds were varied (rating 6.5/7.0/7.5, revenue $50M/$100M/$200M) to test robustness.

## 4. Results

### 4.1 Overall probabilities

| Event | Base | Probability |
|---|---:|---:|
| P(High Rating) | 4,390 | 21.3% |
| P(High Revenue) | 3,353 | 33.7% |
| P(High Rating AND High Revenue) | 3,298 | 9.6% |

### 4.2 By genre

Highest and lowest (genres with at least 30 films; Foreign and TV Movie are too small).

| | P(High Rating \| Genre) | P(High Revenue \| Genre) |
|---|---|---|
| Highest | Documentary 55%, War 43%, History 41% | Animation 68%, Adventure 57%, Fantasy 57% |
| Lowest | Action 15%, Comedy 13%, Horror 8% | Horror 22%, Western 20%, Documentary 7% |

Documentary has the highest chance of a high rating and the lowest chance of high revenue. Horror is low on both. Full tables with n, intervals and lift are in `person6_probability_tables.csv`.

### 4.3 By budget group

| Budget group | P(High Rating) | n | P(High Revenue) | n |
|---|---:|---:|---:|---:|
| Low | 30.4% | 894 | 7.0% | 716 |
| Medium | 20.7% | 1,742 | 25.2% | 1,538 |
| High | 19.0% | 991 | 71.9% | 956 |

### 4.4 Independence of High Rating and High Revenue

- P(High Rating) x P(High Revenue) = 0.082, but P(both) = 0.096.
- P(High Revenue | High Rating) = 40.1% versus 32.5% for the other films.
- Chi-square = 15.35, p < 0.001, Cramer's V = 0.068.

The two events are not independent, but the association is weak.

### 4.5 Threshold sensitivity

With every threshold combination, P(High Revenue) rises steeply with budget group (for example $100M: 7% -> 72%), while P(High Rating) is highest for Low budgets and lower for High budgets. The conclusions do not depend on the chosen thresholds.

## 5. Interpretation

- Roughly 1 in 5 reliably rated films is highly rated; 1 in 3 films with reported revenue reaches $100M.
- Genre matters differently for the two outcomes: critics' favourites (Documentary, War, History) are rarely blockbusters, while Animation, Adventure and Fantasy are likely to earn $100M+.
- Budget group is strongly tied to high revenue but not to high rating. This agrees with Person 7 (T3 small effect, T4 large effect).
- Being highly rated slightly raises the chance of high revenue, but it is far from a guarantee.

## 6. Limitations

- Conditional probability shows association, not causation; franchises, marketing and stars are not controlled.
- Genres overlap, so genre groups are not independent.
- Budget and revenue are missing for many films, so results describe films with reported values; revenue is not adjusted for inflation.
- Films with fewer than 10 votes are excluded from rating probabilities.
- Thresholds are a team choice; small genres (n near 30) have wide intervals.

## 7. Figures and results

- `Figures/person6_genre_high_rating.png`
- `Figures/person6_genre_high_revenue.png`
- `Figures/person6_budget_probabilities.png`
- `data/processed/person6_probability_tables.csv`
- `data/processed/person6_threshold_sensitivity.csv`
