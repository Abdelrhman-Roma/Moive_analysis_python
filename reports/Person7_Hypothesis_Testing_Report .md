# 9. Hypothesis Testing Report (Person 7)

**Goal:** check whether differences in ratings and revenue between movie groups are real or due to chance.
**Significance level:** alpha = 0.05.

## Data used

Input: `tmdb_movies_feature_engineered.csv`

| Exclusion                                                            | Movies removed |
| -------------------------------------------------------------------- | -------------- |
| Status is not Released                                               | 8              |
| T1: fewer than 10 votes (after the step above)                       | 405            |
| T2: revenue or budget missing or below $1,000 (after the first step) | 1,585          |

## T1: Rating of Action-only vs Drama-only movies

- **H0:** the mean rating is the same for the two groups.
- **H1:** the mean ratings are different (two-tailed).
- **Assumptions:** Shapiro-Wilk p < 0.0001 for both groups (not normal). Levene p = 0.0003 (unequal variances).
- **Test:** Welch's t-test. The groups are large, so the test is reliable despite non-normality (Central Limit Theorem).
- **Result:** t = -15.76, p < 0.0001, Cohen's d = -0.71. **Reject H0.**
- **Meaning:** Drama-only movies are rated higher than Action-only movies (6.55 vs 5.97). The difference is medium.

## T2: Revenue across Low, Medium and High budget movies

- **H0:** the distribution of log10(revenue) is the same in the three budget groups.
- **H1:** at least one group is different.
- **Budget groups:** Low: $1,000 to under $10M. Medium: $10M to under $50M. High: $50M or more.
- **Assumptions:** Shapiro-Wilk p < 0.0001 for all groups (not normal). Levene p < 0.0001 (unequal variances).
- **Test:** Kruskal-Wallis, used instead of ANOVA because the assumptions are not met.
- **Result:** H = 1247.48, p < 0.0001, epsilon squared = 0.389. **Reject H0.**
- **Pairwise comparisons:** Mann-Whitney with Bonferroni correction (alpha = 0.05 / 3). All three pairs differ.
- **Meaning:** revenue rises from Low to Medium to High budget. The effect is large.

## Results table

| Test                         | Method         | Statistic | p-value  | Effect size      | Decision  |
| ---------------------------- | -------------- | --------- | -------- | ---------------- | --------- |
| T1: Action vs Drama (rating) | Welch t-test   | -15.76    | < 0.0001 | d = -0.71        | Reject H0 |
| T2: Budget groups (revenue)  | Kruskal-Wallis | 1247.48   | < 0.0001 | epsilon2 = 0.389 | Reject H0 |

## Recommendations

- Take genre into account when comparing movie ratings.
- Use budget group as a variable in revenue analysis and prediction.
- These results are associations, so increasing the budget does not guarantee higher revenue.

## Limitations

- Many movies have no budget or revenue data.
- Movies from the same franchise or director are not fully independent.
- Association is not causation.
