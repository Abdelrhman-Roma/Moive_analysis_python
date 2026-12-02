# Univariate EDA Report

**Project:** Movie Ratings Prediction & Insights
**Section:** 4. Univariate Exploratory Data Analysis
**Owner:** Jana Amr Alsaid Soliman
**Dataset:** Master cleaned movie dataset (TMDB), 4,803 films
**Tools:** Python, pandas, NumPy, Matplotlib, Seaborn, SciPy

---

## 1. Objective

Describe each important variable on its own: its distribution, centre, spread, skewness and outliers, and explain every chart in plain language.

**Variables covered**

- Numeric: `vote_average` (rating), `budget`, `revenue`, `runtime`, `popularity`, `vote_count`, release year
- Categorical (bar charts): release month, genres, original language, status

---

## 2. Methodology

### 2.1 Preparation

- `release_date` was converted to a datetime; `release_year` and `release_month` were extracted.
- `budget` and `revenue` were also expressed in millions of USD (`budget_m`, `revenue_m`) for readability.
- A helper function `describe_var` computes count, mean, median, mode, std, min, Q1, Q3, max, IQR, skewness, kurtosis and the IQR-outlier count/percentage.
- A helper function `plot_numeric` draws a histogram with KDE (mean and median lines), an optional log10-scale histogram and a boxplot.

### 2.2 Quick data check

| Issue | Finding |
|---|---|
| Missing `budget` | 1,037 films (~21.6%) |
| Missing `revenue` | 1,427 films (~29.7%) |
| Missing `runtime` | 37 films |
| Missing `release_date` | 1 film |
| `vote_average` = 0 | 63 films (almost all have 0 votes, so 0 means "never rated", not "terrible") |

Budget and revenue zeros had already been converted to NaN in an earlier step (0 means "unknown", not "free"), so those charts describe only films with a reported value.

### 2.3 Documented analysis decisions

Data is never silently dropped. The rules followed in this section:

| Decision | Rule | Reason |
|---|---|---|
| Rating analysis | Show all films and also the subset with `vote_count >= 10` | A rating from 0-9 votes is unreliable; 0.0 means "no votes" |
| Budget / revenue | Use only non-missing values | Missing = unknown |
| Suspiciously tiny money values | Values below $1,000 are flagged, not removed | e.g. a budget of $25 is almost certainly a data-entry error |
| Skewed variables | Show raw scale and log scale | Raw charts of heavy-tailed data hide the main body of the distribution |
| Outliers | IQR rule (below Q1 − 1.5×IQR or above Q3 + 1.5×IQR); kept in the data | Many "outliers" are real blockbusters, not errors |

**Reliability subset:** 411 films have fewer than 10 votes (62 have none), so the "reliable rating" subset keeps only films with `vote_count >= 10`.

---

## 3. Results by Variable

### 3.1 Rating (`vote_average`)

The average TMDB user score (0-10) and the main target of the project.

- **Shape:** roughly bell-shaped, centred around 6-6.5. For films with at least 10 votes, median = 6.3, mean = 6.23, mild left skew (about −0.48).
- **All films:** mean (6.09) is below the median (6.2) and skew is about −1.96, mainly caused by 63 films rated 0 with no votes, plus a few extreme scores from films with very few votes.
- **Spread:** the middle 50% of films are rated between about 5.6 and 6.8. Scores above 8 or below 4 are rare.
- **Outliers:** mostly the unvoted 0-rated films on the low side, and a few high ones.
- **Takeaway:** any "High Rating" threshold should exclude films with 0 or very few votes, or report the effect of keeping them.

### 3.2 Budget (`budget`)

- **Shape:** strongly right-skewed (skewness ≈ 2.2). Most films have modest budgets with a long tail of expensive ones.
- **Centre and spread:** median ≈ $23M, mean ≈ $37M. The middle 50% are between about $8M and $50M.
- **Outliers:** ≈ 245 films (6.5%), with budgets above roughly $113M. The largest are *Pirates of the Caribbean: On Stranger Tides* ($380M), *At World's End* ($300M) and *Avengers: Age of Ultron* ($280M). They are real blockbusters and are kept.
- **Log scale:** the log10 distribution is much more symmetric, so a log scale is better for correlation and PCA.
- **Data quality:** 32 films have a budget below $1,000 (e.g. $25 or $110), probably entry errors; they should be checked before computing profit or ROI.

### 3.3 Revenue (`revenue`)

- **Shape:** the most skewed money variable (skewness ≈ 3.9), with a very heavy right tail.
- **Centre and spread:** median ≈ $52M, mean ≈ $117M (more than double the median). The middle 50% range from about $15M to $140M.
- **Outliers:** ≈ 299 films (8.9%). *Avatar* (≈ $2.79B), *Titanic* (≈ $1.85B) and *The Avengers* (≈ $1.52B) are at the top. They are legitimate and kept.
- **Log scale:** far more symmetric after the transform.
- **Data quality:** 22 films report revenue below $1,000, which is not plausible for a theatrical release; flagged for the team.

### 3.4 Runtime (`runtime`)

- **Shape:** unimodal and fairly symmetric around 100 minutes, with a mild right skew (≈ 1.8) caused by a few very long films.
- **Centre and spread:** median 104 min, mean 107.7 min, standard deviation ≈ 21. Half of all films run between 94 and 118 minutes.
- **Outliers:** ≈ 147 films (3.1%). The longest is *Carlos* (338 min). 44 films are longer than 3 hours and 8 are shorter than 1 hour; these are unusual but real formats.
- **Takeaway:** a tight, regular range, so runtime is unlikely to be a strong driver on its own.

### 3.5 Popularity (`popularity`)

A TMDB-computed score reflecting recent activity (views, votes, searches, etc.) with no fixed upper limit.

- **Shape:** the most extreme right skew of all variables (≈ 9.7). Almost every film has a low score and a handful have very high values.
- **Centre and spread:** median ≈ 12.9, mean ≈ 21.5. The middle 50% lie between about 4.7 and 28.3.
- **Outliers:** ≈ 275 films (5.7%). Top: *Minions* (≈ 876), *Interstellar* (≈ 724), *Deadpool* (≈ 515).
- **Caveat:** popularity is a snapshot of recent attention, so older classics can score low. It is not a measure of box-office success.
- **Log scale:** the log10 histogram is close to bell-shaped; a log transform is recommended before correlations, PCA or models.

### 3.6 Vote count (`vote_count`)

The number of user votes behind each rating, which indicates how reliable a rating is.

- **Shape:** strongly right-skewed (≈ 3.8). Most films have a few hundred votes or fewer; a few mega-hits exceed ten thousand.
- **Centre and spread:** median 235, mean ≈ 690. Most voted: *Inception* (13,752), then *The Dark Knight* (12,002).
- **Outliers:** ≈ 504 films (10.5%), the highest share of any variable, showing how unevenly audience attention is spread.
- **Reliability:** 62 films have 0 votes and 411 films (8.6%) have fewer than 10 votes. Their ratings are not trustworthy, which supports using a minimum vote count.

### 3.7 Release year and month

- **Shape (year):** heavily left-skewed (≈ −2.3). Data spans 1916 to 2017, but most films are recent: median year 2005, middle 50% between 1999 and 2011.
- **Decades:** the 2000s have the most films (≈ 2,048), followed by the 2010s (≈ 1,446). Before 1980 there are fewer than 300 films in total, so conclusions about older cinema rest on small samples.
- **Outliers:** ≈ 274 films (5.7%), all older films (before roughly 1981); valid but rare.
- **Incomplete years:** the data ends in 2016-2017 (≈ 104 films in 2016 and only 1 in 2017), so a drop there should not be read as lower production.
- **Release month:** releases are fairly evenly spread through the year, with a clear peak in **September (588 films)** and the lowest counts in **February and November (326 each)**. This chart only counts releases; it says nothing about quality or earnings.

### 3.8 Categorical variables

**Genres**

- Drama (2,297), Comedy (1,722), Thriller (1,274) and Action (1,154) dominate. Niche genres such as Documentary (110), Western (82), Foreign (34) and TV Movie (8) have few films.
- A film can have several genres, so counts add up to more than the number of films.
- Most films have 2-3 genres (mean ≈ 2.5); 28 films have none and a few have up to 7.
- Small genres will give unstable percentages later, so a minimum group size should be agreed before comparing genres.

**Original language**

- About 93.8% of films (4,505) are originally in English. French, Spanish, Chinese and German each have fewer than about 70 films, so language is too imbalanced to be a useful grouping variable.

**Status**

- 4,795 of 4,803 films (99.8%) are "Released". Only 8 are "Rumored" or "Post Production"; these are unreleased and should arguably be excluded from rating and revenue analysis.

---

## 4. Summary of All Numeric Variables

| Variable | Typical value (median) | Shape | Outlier share | Main note |
|---|---|---|---|---|
| Rating (`vote_average`) | 6.2 (6.3 if votes ≥ 10) | Roughly bell-shaped, left tail | 3.2% | 63 films rated 0 have no votes |
| Budget | ≈ $23M | Strong right skew (2.2) | 6.5% | 32 budgets under $1,000 look wrong |
| Revenue | ≈ $52M | Very strong right skew (3.9) | 8.9% | Mean is more than 2× the median |
| Runtime | 104 min | Near-symmetric, mild right skew (1.8) | 3.1% | 44 films over 3 hours |
| Popularity | ≈ 12.9 | Extreme right skew (9.7) | 5.7% | Snapshot score, not box office |
| Vote count | 235 | Strong right skew (3.8) | 10.5% | 411 films have fewer than 10 votes |
| Release year | 2005 | Left skew (−2.3) | 5.7% | 2016-2017 are incomplete years |

Popularity, revenue, vote count and budget are strongly right-skewed (skewness above 2); runtime is moderately right-skewed (≈ 1.8); release year and rating are left-skewed. Heavily skewed variables are dominated by a few extreme values, so **medians describe the typical film better than means**, and a **log transform is recommended** before correlation, PCA or modelling.

---

## 5. Conclusion

**Main findings**

1. The typical film is a mid-budget (≈ $23M), roughly 104-minute, English-language film rated about 6.2 and released in the 2000s or 2010s.
2. Budget, revenue, popularity and vote count are heavily right-skewed: a few blockbusters dominate the averages, so the median is the better descriptor. A log scale makes these variables much more symmetric.
3. Ratings are roughly bell-shaped around 6.3, but are only reliable for films with enough votes.
4. Most outliers are real films (blockbusters, very long or older films), so they were kept in the data.

**Data-quality issues**

- 32 budgets and 22 revenues below $1,000
- 63 films rated 0 (no votes) and 411 films with fewer than 10 votes
- 8 unreleased films
- Incomplete years 2016-2017

**Limitations**

- This section is descriptive only and does not show how variables relate to each other.
- Budget and revenue exist only for films with a reported value and are not adjusted for inflation.
- Results mostly describe English-language films released after 1990.

**Recommendations for next steps**

- Apply a minimum vote count (e.g. `vote_count >= 10`) for any rating-based analysis or target definition.
- Log-transform budget, revenue, popularity and vote count before correlation, PCA or modelling.
- Review and correct (or exclude from profit/ROI) the suspiciously tiny budget and revenue values.
- Exclude unreleased films (Rumored / Post Production) from rating and revenue analysis.
- Agree on a minimum group size before comparing genres.
