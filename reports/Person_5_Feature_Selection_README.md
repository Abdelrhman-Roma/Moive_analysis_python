# Person 5 – Feature Selection

## 1. Overview

Person 5 was responsible for the **Feature Selection** stage of the TMDB Movies project.

The main objective was to identify the most useful features for explaining and predicting a movie's average rating (`vote_average`). This stage examined the relationship between candidate features and the target, checked for redundant information, ranked features statistically, and selected a final set of ten features.

**Target variable:** `vote_average`

**Input dataset:** `../data/processed/tmdb_movies_feature_engineered.csv`

**Random state:** `42` (used by Mutual Information)

---

## 2. Libraries and Tools

The notebook used the following Python libraries:

- **Pandas:** loading, cleaning, filtering, and organizing the dataset.
- **Matplotlib:** plotting feature-correlation and feature-selection results.
- **Seaborn:** creating a correlation heatmap.
- **Scikit-learn:**
  - `SelectKBest`
  - `f_regression`
  - `mutual_info_regression`

---

## 3. Loading the Feature-Engineered Dataset

The notebook loaded the previously prepared feature-engineered dataset:

```python
data = "../data/processed/tmdb_movies_feature_engineered.csv"
RANDOM_STATE = 42

df = pd.read_csv(data)
```

The original dataset contained:

- **4,803 rows**
- **47 columns**

The target selected for this task was `vote_average`, representing the movie's average rating.

---

## 4. Preparing the Data for Feature Selection

### 4.1 Removing movies without valid ratings or votes

Movies with a zero average rating or zero vote count were excluded:

```python
target = "vote_average"

data_clean = df[df["vote_average"] > 0]
data_clean = data_clean[data_clean["vote_count"] > 0]
```

Results:

| Stage | Number of rows |
|---|---:|
| Original dataset | 4,803 |
| After filtering | 4,740 |
| Removed | 63 |

This ensured that the analysis focused on movies with a recorded rating and at least one vote.

### 4.2 Defining the candidate features

The notebook grouped the candidate features into two categories.

**A. Numeric and release-related features (6):**

- `budget`
- `popularity`
- `runtime`
- `vote_count`
- `release_year`
- `release_month`

**B. Genre indicator features (20):**

- `genre_action`
- `genre_adventure`
- `genre_animation`
- `genre_comedy`
- `genre_crime`
- `genre_documentary`
- `genre_drama`
- `genre_family`
- `genre_fantasy`
- `genre_foreign`
- `genre_history`
- `genre_horror`
- `genre_music`
- `genre_mystery`
- `genre_romance`
- `genre_science_fiction`
- `genre_tv_movie`
- `genre_thriller`
- `genre_war`
- `genre_western`

In total, the notebook initially considered **26 candidate features**.

### 4.3 Checking missing values

Missing values were checked in the six numeric and release-related columns.

| Feature | Missing values |
|---|---:|
| budget | 985 |
| popularity | 0 |
| runtime | 24 |
| vote_count | 0 |
| release_year | 0 |
| release_month | 0 |

The notebook removed rows with missing values in `budget`, `runtime`, or `release_year`:

```python
data_clean = data_clean.dropna(
    subset=["budget", "runtime", "release_year"]
)
```

After this operation, **3,752 rows remained**.

The notebook therefore went from 4,803 original rows to 3,752 rows for the feature-selection analysis.

---

## 5. Separating Features and Target

The input variables and target variable were separated:

```python
X = data_clean[features]
y = data_clean[target]
```

- `X` contains the candidate explanatory features.
- `y` contains the movie average ratings (`vote_average`).

This prepared the data for correlation analysis and statistical feature scoring.

---

## 6. Correlation Analysis

The notebook calculated the correlation between each candidate feature and `vote_average`:

```python
correlation = X.corrwith(y)
correlation = correlation.sort_values()
```

A horizontal bar chart was created to make positive and negative relationships easier to compare.

### 6.1 Main correlation results

| Feature | Correlation with `vote_average` |
|---|---:|
| runtime | +0.397095 |
| vote_count | +0.372147 |
| popularity | +0.294280 |
| genre_drama | +0.286825 |
| genre_history | +0.123012 |
| release_month | +0.120587 |
| genre_war | +0.109418 |
| budget | +0.002903 |
| genre_action | -0.110982 |
| genre_comedy | -0.162628 |
| genre_horror | -0.180930 |
| release_year | -0.208032 |

### 6.2 Interpretation

The strongest positive correlations in the notebook were:

1. `runtime`
2. `vote_count`
3. `popularity`
4. `genre_drama`

Some genres, including Drama, History, and War, had positive correlations with average rating in this dataset. Horror, Comedy, and Action had negative correlations.

`budget` had a correlation close to zero (+0.002903), suggesting almost no linear relationship with average rating in this analysis.

**Important:** Correlation describes an observed relationship; it does not prove that one variable causes a change in another.

---

## 7. Detecting Redundant Features

The notebook created a heatmap showing correlations among the numeric and release-related features:

```python
sns.heatmap(X[other_cols].corr(), annot=True, cmap="coolwarm")
```

The heatmap showed a strong correlation between:

- `popularity`
- `vote_count`

Their reported correlation was approximately **0.76**.

Because these two features contained similar information, the notebook decided to retain `vote_count` and remove `popularity`.

```python
X = data_clean[features].drop(columns=["popularity"])
```

The candidate feature count decreased from **26 to 25**.

This step aimed to reduce redundancy among the inputs.

---

## 8. Statistical Feature Selection

Two statistical approaches were used to evaluate the remaining 25 features.

### 8.1 SelectKBest with F-regression

The notebook initialized and fitted `SelectKBest` using `f_regression`:

```python
selector = SelectKBest(
    score_func=f_regression,
    k="all"
)

selector.fit(X, y)
```

The notebook used `k="all"` to calculate scores for every candidate feature rather than immediately selecting a fixed number.

The resulting output included:

- **F-score:** measures the strength of the feature's individual linear relationship with the target in the F-test.
- **p-value:** indicates the statistical evidence against the null hypothesis of no linear association.

A higher F-score indicates a stronger individual association in this test. A p-value below 0.05 was treated as statistically significant in the notebook.

### 8.2 Mutual Information

The notebook also calculated Mutual Information:

```python
mi = mutual_info_regression(
    X,
    y,
    random_state=RANDOM_STATE
)
```

Mutual Information estimates how much information a feature provides about the target. Unlike the F-test, it can detect certain non-linear dependencies.

The notebook combined the results into one table:

```python
scores = pd.DataFrame({
    "feature": X.columns,
    "F_score": selector.scores_,
    "p_value": selector.pvalues_,
    "mutual_info": mi
})

scores = scores.sort_values(
    "F_score",
    ascending=False
)
```

### 8.3 Feature scores

The highest-ranked features were:

| Rank | Feature | F-score | p-value |
|---:|---|---:|---:|
| 1 | runtime | 702.014650 | 6.031358e-142 |
| 2 | vote_count | 602.838911 | 1.423886e-123 |
| 3 | genre_drama | 336.162372 | 5.595462e-72 |
| 4 | release_year | 169.630564 | 5.864644e-38 |
| 5 | genre_horror | 126.913490 | 5.638968e-29 |
| 6 | genre_comedy | 101.873389 | 1.183479e-23 |
| 7 | genre_history | 57.617147 | 3.994410e-14 |
| 8 | release_month | 55.334606 | 1.253451e-13 |
| 9 | genre_action | 46.764889 | 9.305534e-12 |
| 10 | genre_war | 45.440165 | 1.814793e-11 |

The notebook also plotted the F-scores in a horizontal bar chart to compare the relative strength of the features.

---

## 9. Final Feature Selection

The notebook selected features with a p-value below 0.05, sorted them by F-score, and retained the top ten:

```python
significant = scores[scores["p_value"] < 0.05]
selected = significant.head(10)

selected_features = list(selected["feature"])
```

### 9.1 Final selected features

The final selected feature list was:

1. `runtime`
2. `vote_count`
3. `genre_drama`
4. `release_year`
5. `genre_horror`
6. `genre_comedy`
7. `genre_history`
8. `release_month`
9. `genre_action`
10. `genre_war`

These features were selected because they had the ten highest F-scores among the features passing the notebook's p-value threshold.

### 9.2 Saving the selected features

The notebook exported the final feature names to a CSV file:

```python
selected[["feature"]].to_csv(
    "selected_features.csv",
    index=False
)
```

The output file is named:

`selected_features.csv`

It contains one column, `feature`, with the ten selected feature names. The notebook saves it in its current working directory.

---

## 10. Features Not Selected or Removed

The notebook's decisions can be summarized as follows.

| Feature or group | Decision | Reason stated or supported by the notebook |
|---|---|---|
| popularity | Removed before statistical selection | Highly correlated with `vote_count` (approximately 0.76); `vote_count` was retained. |
| budget | Not selected | Almost zero correlation with rating and a p-value of approximately 0.859. |
| profit | Excluded from candidate features | Identified in the notebook as a leakage feature. |
| roi_pct | Excluded from candidate features | Identified in the notebook as a leakage feature. |
| revenue | Excluded from candidate features | Identified in the notebook as a leakage feature. |
| budget_group | Excluded from candidate features | Identified in the notebook as a leakage feature. |
| genre_romance | Not selected | p-value was approximately 0.133, above 0.05. |
| genre_mystery | Not selected | p-value was approximately 0.350, above 0.05. |
| genre_foreign | Not selected | p-value was approximately 0.404, above 0.05. |

The leakage-related variables were not part of the 26 candidate features used in the analysis. The notebook explicitly documents them as excluded because of leakage concerns.

---

## 11. Limitations

The notebook identified the following limitations:

1. **Individual feature testing:** SelectKBest evaluates each feature independently and does not account for combinations or interactions between features.
2. **Linear relationship emphasis:** F-regression mainly measures linear relationships, so it may not capture every useful pattern.
3. **Availability of vote_count:** The number of votes is only known after a movie has been released. It may not be suitable for a prediction made before release.
4. **Rows removed due to missing values:** Movies with missing `budget` or `runtime` were removed, reducing the dataset to 3,752 rows.
5. **Rare genres:** Features such as `genre_tv_movie` may produce less reliable results because the genre is rare.
6. **Correlation is not causation:** A correlation between a feature and rating does not establish a causal relationship.

---

## 12. Final Outcome and Deliverables

Person 5 completed the following work:

- Loaded the feature-engineered TMDB dataset.
- Defined `vote_average` as the target variable.
- Removed movies with zero ratings or zero vote counts.
- Defined 26 candidate features: six numeric/release-related features and twenty genre indicators.
- Checked missing values and removed rows missing budget, runtime, or release year.
- Calculated and visualized feature-to-target correlations.
- Examined correlations among numeric features using a heatmap.
- Removed `popularity` because it was redundant with `vote_count`.
- Applied `SelectKBest` with F-regression.
- Calculated Mutual Information scores.
- Ranked features using F-scores and p-values.
- Selected the ten highest-ranked statistically significant features.
- Exported the selected feature names to `selected_features.csv`.
- Documented the reasons for feature decisions and the limitations of the analysis.

**Final result:** 10 selected features from the 25 features evaluated statistically, using 3,752 movie records.

The selected features can be used as the reduced input feature set for a subsequent modeling stage, subject to the project's prediction-time requirements. In particular, `vote_count` should be reconsidered if the intended prediction must happen before a movie receives audience votes.

---

## 13. Important Technical Notes

- The notebook computes Mutual Information and includes it in the score table, but the final selection is based on the p-value filter and F-score ordering. Mutual Information is not used as a selection threshold.
- The notebook does not show a train/test split or a predictive-model evaluation in this feature-selection stage.
- The final CSV contains feature names only; it does not contain the transformed movie dataset.
- The notebook's final ten features are the actual output of its executed selection code.
