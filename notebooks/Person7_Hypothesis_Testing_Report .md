# Hypothesis Testing Report

**Project:** Movie Ratings Prediction & Insights
**Section:** 9. Hypothesis Testing
**Owner:** Person 7
**Notebook:** `Person7_Hypothesis_Testing.ipynb`
**Dataset:** `data/processed/tmdb_movies_feature_engineered.csv` (4,803 films, 47 columns)
**Tools:** Python, pandas, NumPy, SciPy, Matplotlib, Seaborn

---

## 1. Objective

Check whether differences in ratings and revenue between movie groups are statistically significant, and how large they are.

## 2. Methodology

- Significance level: alpha = 0.05.
- Only released movies are used (8 unreleased films removed).
- Rating tests (T1, T3): `vote_count >= 10`, giving 4,390 films (413 removed). T3 also drops 763 films without a budget group.
- Revenue tests (T2, T4): `revenue >= $1,000` and a valid budget group, giving 3,210 films (1,593 removed).
- Revenue is analysed as `log10(revenue)` because it is strongly right-skewed.
- Budget groups: Low (< $10M), Medium ($10M to < $50M), High (>= $50M).
- Assumptions: Shapiro-Wilk (on up to 500 sampled films per group) and Q-Q plots for normality, Levene for equal variances.
- Two groups: Welch t-test when variances differ, checked with Mann-Whitney.
- Three groups: one-way ANOVA, or Kruskal-Wallis when variances differ, followed by pairwise Mann-Whitney with Bonferroni correction.
- Effect sizes: Cohen's d (two groups), epsilon squared (Kruskal-Wallis).

Shapiro-Wilk rejected normality in every group (p < 0.01). The groups are large, and the two-group results were confirmed with a non-parametric test.

## 3. Results

| Test | Question | Group sizes | Method | Statistic | p-value | Effect size | Decision |
|---|---|---|---|---|---|---|---|
| T1 | Rating: Action-only vs Drama-only | 795 / 1,770 | Welch t-test | t = -15.76 | < 0.0001 | d = -0.71 (medium) | Reject H0 |
| T2 | log10 revenue: High vs Low budget | 956 / 716 | Welch t-test | t = 36.64 | < 0.0001 | d = 1.95 (large) | Reject H0 |
| T3 | Rating across budget groups | 894 / 1,742 / 991 | Kruskal-Wallis | H = 60.69 | < 0.0001 | epsilon² = 0.017 (small) | Reject H0 |
| T4 | log10 revenue across budget groups | 716 / 1,538 / 956 | Kruskal-Wallis | H = 1247.48 | < 0.0001 | epsilon² = 0.389 (large) | Reject H0 |

Group sizes for T3 and T4 are listed as Low / Medium / High.

## 4. Interpretation

### T1: Action-only vs Drama-only rating
Action-only films average 5.97 and Drama-only films 6.55, a difference of 0.58 points. Mann-Whitney agrees with the t-test.

### T2: High vs Low budget revenue
The typical (geometric mean) revenue of High-budget films is about 20.1 times that of Low-budget films.

### T3: Rating across budget groups
Mean ratings are Low 6.44, Medium 6.21, High 6.21. Low differs from both Medium and High; Medium and High show no significant difference. Budget group accounts for only about 1.7% of the variation in ratings (rank-based), so the practical importance is small.

### T4: Revenue across budget groups
Mean log10 revenue is Low 6.91, Medium 7.60, High 8.21. All three pairs differ significantly. The effect is large (epsilon² = 0.389).

## 5. Conclusion

Budget group is strongly associated with revenue but only weakly with rating. Action-only and Drama-only films differ moderately in rating.

## 6. Limitations

- Association is not causation: marketing, franchises, stars and studio size may be involved.
- With large samples, small differences can be significant, so effect sizes matter.
- Budget and revenue have many missing values, and films with fewer than 10 votes are excluded from rating tests.
- Observations are not fully independent (shared franchises and directors).
- Kruskal-Wallis compares rank distributions rather than means; group means are shown for description.

## 7. Figures and results

Results table: [person7_test_results.csv](../data/processed/person7_test_results.csv)

![T1 boxplot](../Figures/person7_T1_boxplot.png)

![T1 qqplots](../Figures/person7_T1_qqplots.png)

![T2 revenue histograms](../Figures/person7_T2_revenue_histograms.png)

![T2 qqplots](../Figures/person7_T2_qqplots.png)

![T3 boxplot](../Figures/person7_T3_boxplot.png)

![T3 qqplots](../Figures/person7_T3_qqplots.png)

![T4 boxplot](../Figures/person7_T4_boxplot.png)

![T4 qqplots](../Figures/person7_T4_qqplots.png)
