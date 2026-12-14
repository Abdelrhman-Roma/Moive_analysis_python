# 🎬 Movie Ratings Prediction & Insights

## Final Team Project Report

A statistical analysis of the **TMDB 5000 Movie Dataset** to investigate movie ratings, box-office revenue, audience engagement, genre relationships, and the factors associated with movie success.

---

## 📌 1. Problem Definition

Movie success is influenced by several factors, including production budget, genre, runtime, popularity, audience engagement, and release timing.

The main objective of this project is to analyze these factors and understand their relationships with movie ratings and revenue using statistical analysis and data science techniques.

### Research Questions

- Is there a relationship between movie budget and revenue?
- Does runtime affect or relate to movie ratings?
- Is popularity associated with box-office revenue?
- Do different genres have different average ratings?
- Are high-budget movies more likely to achieve high revenue?
- Which features have the strongest statistical relationship with movie ratings?
- Can PCA reveal patterns among movie genres?

## 📚 2. Literature Review

The project is based on established data science and statistical techniques:

- **Exploratory Data Analysis (EDA):** Understanding distributions, identifying outliers, and discovering patterns.
- **Correlation Analysis:** Measuring relationships between numerical variables using Pearson and Spearman correlation.
- **Hypothesis Testing:** Investigating differences between movie groups using Welch's t-test and Kruskal-Wallis.
- **Probability Analysis:** Estimating the likelihood of high ratings and high revenue.
- **Feature Selection:** Identifying relevant variables using F-regression and Mutual Information.
- **Principal Component Analysis (PCA):** Reducing dimensionality and exploring relationships between movie genres.

## 📊 3. Dataset Description

**Dataset:** TMDB 5000 Movie Dataset (Kaggle)

The project uses two source files:

| Dataset | Rows | Columns |
|---|---:|---:|
| TMDB Movies | 4,803 | 20 |
| TMDB Credits | 4,803 | 4 |

### Main Features

- Budget
- Revenue
- Genres
- Popularity
- Runtime
- Vote Average
- Vote Count
- Release Date
- Cast
- Crew

### Final Datasets

| Dataset | Dimensions |
|---|---|
| Cleaned Master Dataset | 4,803 × 22 |
| Feature-Engineered Dataset | 4,803 × 47 |

## 🧹 4. Data Acquisition and Cleaning

The first stage focused on acquiring, investigating, cleaning, and merging the source datasets.

### Main Cleaning Operations

1. Loaded the movies and credits datasets using Pandas.
2. Inspected data types, missing values, and duplicate records.
3. Validated movie IDs before merging.
4. Converted zero budget values into missing values.
5. Converted zero revenue values into missing values.
6. Converted zero runtime values into missing values.
7. Converted `release_date` into datetime format.
8. Merged the datasets using `id` and `movie_id`.
9. Validated the final merged dataset.

### Important Data Quality Findings

| Column | Missing Values |
|---|---:|
| Budget | 1,037 |
| Revenue | 1,427 |
| Runtime | 37 |
| Release Date | 1 |
| Homepage | 3,091 |
| Tagline | 844 |
| Overview | 3 |

**Final Result:** 4,803 rows and 22 columns.

No movie records were deleted during the main cleaning process.

## ⚙️ 5. Feature Engineering

New features were created to support statistical analysis.

| Feature | Description |
|---|---|
| `release_year` | Year extracted from release date |
| `release_month` | Month extracted from release date |
| `genre_*` | Binary indicators for movie genres |
| `profit` | Revenue minus budget |
| `roi_pct` | Return on investment percentage |
| `budget_group` | Low, Medium, or High budget category |

### Budget Classification

- Low: $1,000 to less than $10M
- Medium: $10M to less than $50M
- High: $50M or more

## 📈 6. Exploratory Data Analysis

### 6.1 Univariate Analysis

Analyzed the distribution, mean, median, standard deviation, skewness, and outliers of important variables.

Main findings:

- Average movie rating is approximately 6.09.
- Median movie budget is approximately $23M.
- Median movie revenue is approximately $52M.
- Median movie runtime is 104 minutes.
- Median popularity is approximately 12.9.
- Median vote count is 235.

Categorical analysis also investigated genres, original languages, release months, and movie status.

### 6.2 Bivariate and Multivariate Analysis

The following relationships were investigated:

| Relationship | Pearson Correlation |
|---|---:|
| Budget vs Revenue | 0.71 |
| Rating vs Vote Count | 0.35 |
| Popularity vs Revenue | 0.60 |
| Runtime vs Rating | 0.39 |

Additional analysis examined correlation matrices, outliers, and confounding effects.

**Important Finding:** Popularity and vote count have a very strong Spearman correlation of approximately 0.96. Controlling for vote count reduces the popularity–revenue association substantially.

All findings represent associations, not proof of causation.

## 🧪 7. Hypothesis Testing

Significance level: **α = 0.05**

Two main statistical tests were conducted.

### Test 1: Action vs Drama Ratings

- H0: The mean ratings are equal.
- H1: The mean ratings are different.
- Method: Welch's t-test.

Results:

| Metric | Result |
|---|---:|
| Action-only Mean Rating | 5.97 |
| Drama-only Mean Rating | 6.55 |
| t-statistic | -15.76 |
| p-value | < 0.0001 |
| Cohen's d | -0.71 |

**Conclusion:** Reject H0. Drama-only movies have significantly higher mean ratings in the analyzed sample.

### Test 2: Revenue Across Budget Groups

- H0: Revenue distributions are equal across budget groups.
- H1: At least one group differs.
- Method: Kruskal-Wallis test.

Results:

| Metric | Result |
|---|---:|
| H-statistic | 1247.48 |
| p-value | < 0.0001 |
| Epsilon Squared | 0.389 |

**Conclusion:** Reject H0. Revenue differs significantly across budget groups. All three pairwise comparisons were significant after Bonferroni correction.

## 🎲 8. Probability Analysis

Defined two main events:

- High Rating: `vote_average >= 7.0`
- High Revenue: `revenue >= $100M`

### Overall Probabilities

| Event | Probability |
|---|---:|
| High Rating | 21.3% |
| High Revenue | 33.7% |
| High Rating AND High Revenue | 9.6% |

### Probability by Budget Group

| Budget Group | High Rating | High Revenue |
|---|---:|---:|
| Low | 30.4% | 7.0% |
| Medium | 20.7% | 25.2% |
| High | 19.0% | 71.9% |

### Main Findings

- High-budget movies have a much higher probability of reaching $100M revenue.
- Low-budget movies have the highest probability of achieving a rating of 7 or higher.
- High ratings do not guarantee high revenue.
- Genre influences the probability of achieving high ratings and high revenue differently.

## 🎯 9. Feature Selection

**Target Variable:** `vote_average`

The feature selection process initially considered 26 candidate features.

### Techniques Used

1. Correlation Analysis
2. Correlation Heatmap
3. F-regression
4. SelectKBest
5. Mutual Information

Popularity was removed because of its redundancy with vote count.

### Final Selected Features

| Rank | Feature |
|---:|---|
| 1 | runtime |
| 2 | vote_count |
| 3 | genre_drama |
| 4 | release_year |
| 5 | genre_horror |
| 6 | genre_comedy |
| 7 | genre_history |
| 8 | release_month |
| 9 | genre_action |
| 10 | genre_war |

These features were selected based on statistical significance and F-score ranking.

## 📉 10. Principal Component Analysis (PCA)

PCA was applied to the 20 genre indicator features.

### Methodology

1. Selected the 20 genre columns.
2. Checked missing values and unique values.
3. Removed 28 movies without recorded genres.
4. Standardized the genre features using `StandardScaler`.
5. Applied PCA with two components.
6. Analyzed explained variance and component weights.
7. Visualized movie coordinates and genre contributions.

### PCA Results

| Component | Explained Variance |
|---|---:|
| PC1 | 11.33% |
| PC2 | 10.83% |
| **Total** | **22.16%** |

### Main Findings

- PC1 captures the largest variance direction.
- PC2 captures the second-largest independent variance direction.
- Family, Animation, and Comedy have strong positive PC1 weights.
- Thriller and Crime have negative PC1 weights.
- Action, Adventure, and Science Fiction have positive PC2 weights.
- Drama and Romance have negative PC2 weights.

The two components provide a simplified visualization of genre relationships but preserve only 22.16% of the total variance.

## 🔄 11. Project Workflow

```mermaid
flowchart TD
    A[Problem Definition] --> B[Data Acquisition]
    B --> C[Data Inspection]
    C --> D[Data Cleaning]
    D --> E[Dataset Merging]
    E --> F[Feature Engineering]
    F --> G[Univariate EDA]
    G --> H[Bivariate and Multivariate EDA]
    H --> I[Hypothesis Testing]
    I --> J[Probability Analysis]
    J --> K[Feature Selection]
    K --> L[PCA]
    L --> M[Final Insights and Conclusions]
```

## 🏆 12. Final Conclusions

The project revealed several important insights:

1. Movie budget and revenue have a strong positive association.
2. Movie ratings and commercial success are different dimensions of performance.
3. Drama-only movies have higher average ratings than Action-only movies in the tested sample.
4. High-budget movies are more likely to achieve high revenue.
5. Popularity is strongly associated with audience vote count.
6. Runtime has a moderate positive association with movie ratings.
7. Genre plays an important role in both rating and revenue analysis.
8. Feature selection identified ten statistically relevant candidate features.
9. PCA provided a two-dimensional representation of movie genre relationships.

## ⚠️ 13. Limitations and Future Work

### Limitations

- Missing budget and revenue values affect financial analysis.
- Financial values are not adjusted for inflation.
- The dataset is dominated by English-language movies.
- Some genres have relatively small sample sizes.
- Statistical associations do not establish causation.
- Feature selection was performed using individual statistical tests.
- PCA's first two components explain only 22.16% of the variance.

### Future Work

- Develop and evaluate machine learning models for movie rating prediction.
- Compare regression algorithms.
- Apply cross-validation and proper train/test splitting.
- Improve feature selection using model-based techniques.
- Investigate additional variables such as directors, cast, and production companies.
- Explore additional PCA components and alternative dimensionality-reduction techniques.

**Note:** The current submitted work covers statistical analysis and feature exploration. A trained and evaluated machine-learning prediction model is not included in the documented project results.

## 👥 14. Team Contributions

| Person | Responsibility |
|---|---|
| Person 1 — Abdelrhman Taha | Data Acquisition & Data Cleaning |
| Person 2 — Jana Amr Alsaid Soliman | Univariate EDA |
| Person 3 — Basma Gamal | Bivariate & Multivariate EDA |
| Person 4 | Feature Engineering & Feature Dictionary |
| Person 5 | Feature Selection |
| Person 6 | Probability Analysis |
| Person 7 | Hypothesis Testing |
| Person 8 | PCA & Final Insights |

## 📚 15. References

1. Kaggle — [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
2. Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
3. Welch, B. L. (1947). The generalization of Student's problem when several different population variances are involved. *Biometrika*.
4. Kruskal, W. H., & Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis. *Journal of the American Statistical Association*.
5. Mann, H. B., & Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. *The Annals of Mathematical Statistics*.
6. [Scikit-learn — Feature Selection](https://scikit-learn.org/stable/modules/feature_selection.html)
7. Jolliffe, I. T. (2002). *Principal Component Analysis* (2nd ed.). Springer.
8. [Scikit-learn — Principal Component Analysis](https://scikit-learn.org/stable/modules/decomposition.html#pca)

---

**Project:** Movie Ratings Prediction & Insights  
**Dataset:** TMDB 5000 Movie Dataset  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Scikit-learn

