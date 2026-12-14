# Hypothesis Testing

Significance level: **alpha = 0.05**. If p-value < alpha we reject H0.

## T1: Rating of Action-only vs Drama-only movies

* **H0:** the mean rating is the same for the two groups.
* **H1:** the mean ratings are different.

| Group | n | Mean rating |
|---|---|---|
| Action only | 795 | 5.97 |
| Drama only | 1770 | 6.55 |

**Assumptions:** Shapiro-Wilk p < 0.05 for both groups (not normal) and Levene p = 0.0003 (variances are different). We use Welch's t-test. The groups are large, so it is still reliable.

![Rating by genre group](t1_rating_boxplot.png)

## T2: Revenue across Low, Medium and High budget movies

* **H0:** the mean log10(revenue) of the two groups is the same.
* **H1:** the two means are different.

| Budget group | n | Mean log10(revenue) |
|---|---|---|
| Low (< $10M) | 716 | 6.91 |
| Medium ($10M to $50M) | 1538 | 7.60 |
| High (>= $50M) | 956 | 8.21 |

**Assumptions:** the data are not normal and the variances are different, so we use Welch's t-test for each pair. There are 3 tests, so we use Bonferroni: alpha = 0.05 / 3 = 0.0167.

![Revenue by budget group](t2_revenue_boxplot.png)

## Results

| Test | Method | t | p-value | alpha | Decision |
|---|---|---|---|---|---|
| Action vs Drama (rating) | Welch t-test | -15.76 | 1.67e-51 | 0.05 | Reject H0 |
| Low vs Medium (revenue) | Welch t-test | -19.25 | 3.59e-71 | 0.0167 | Reject H0 |
| Low vs High (revenue) | Welch t-test | -36.64 | 2.16e-189 | 0.0167 | Reject H0 |
| Medium vs High (revenue) | Welch t-test | -27.97 | 4.10e-149 | 0.0167 | Reject H0 |

## Conclusions

1. **T1:** We reject H0. Drama-only movies are rated higher than Action-only movies (6.55 vs 5.97). Cohen's d = -0.71, a medium difference.
2. **T2:** We reject H0 for all three pairs. Revenue rises from Low to Medium to High budget, so higher-budget movies usually earn more.

**Limitations:** many movies have no budget or revenue data. These results show **associations, not causes**.
