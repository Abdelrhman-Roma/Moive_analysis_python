# Person 8 – Principal Component Analysis (PCA) and Final Insights

## 1. Overview

Person 8 was responsible for applying **Principal Component Analysis (PCA)** to the TMDB movie dataset to explore similarities and broad relationships between movie genres.

The notebook focuses on the 20 genre indicator columns created during feature engineering. It standardizes these features, reduces them to two principal components, evaluates explained variance, and visualizes both movies and genre component weights.

**Input dataset:** `../data/processed/tmdb_movies_feature_engineered.csv`

**Target variable:** None. This notebook performs exploratory dimensionality reduction; it does not train a prediction model.

---

## 2. Libraries and Tools

The notebook imports:

- **Pandas:** loading the dataset and organizing feature/component data.
- **NumPy:** numerical operations and checking unique feature values.
- **Matplotlib:** creating PCA plots and charts.
- **Seaborn:** imported, but not used in the executed PCA workflow.
- **Scikit-learn:**
  - `StandardScaler` for standardization.
  - `PCA` for dimensionality reduction.

---

## 3. Loading the Dataset

The feature-engineered dataset was loaded:

```python
df = pd.read_csv(
    "../data/processed/tmdb_movies_feature_engineered.csv"
)
```

The loaded dataset had:

- **4,803 rows**
- **47 columns**

The columns included movie information, financial variables, release information, and 20 genre indicator features.

---

## 4. Selecting Genre Features

The notebook automatically identified all columns whose names start with `genre_`:

```python
genre_cols = [
    col for col in df.columns
    if col.startswith("genre_")
]

X = df[genre_cols].copy()
```

This selected the following 20 genre features:

1. `genre_action`
2. `genre_adventure`
3. `genre_animation`
4. `genre_comedy`
5. `genre_crime`
6. `genre_documentary`
7. `genre_drama`
8. `genre_family`
9. `genre_fantasy`
10. `genre_foreign`
11. `genre_history`
12. `genre_horror`
13. `genre_music`
14. `genre_mystery`
15. `genre_romance`
16. `genre_science_fiction`
17. `genre_tv_movie`
18. `genre_thriller`
19. `genre_war`
20. `genre_western`

The resulting feature matrix initially had **4,803 rows and 20 columns**.

These columns are multi-hot encoded: a movie can have more than one genre, so multiple genre columns can equal 1 for the same movie.

---

## 5. Data Validation and Genre Exploration

Before applying PCA, the notebook checked the selected genre matrix.

### 5.1 Missing values

```python
print("Total missing values:", X.isna().sum().sum())
```

**Result:** 0 missing values.

### 5.2 Unique values

```python
print("Unique values:", np.unique(X.to_numpy()))
```

**Result:** `[0, 1]`

This confirmed that the selected genre columns contained binary indicator values.

### 5.3 Movies without genres

```python
(X.sum(axis=1) == 0).sum()
```

**Result:** 28 movies had no recorded genre indicators.

### 5.4 Genre frequencies

The notebook counted how many movies had each genre:

| Genre | Movie count |
|---|---:|
| Drama | 2,297 |
| Comedy | 1,722 |
| Thriller | 1,274 |
| Action | 1,154 |
| Romance | 894 |
| Adventure | 790 |
| Crime | 696 |
| Science Fiction | 535 |
| Horror | 519 |
| Family | 513 |
| Fantasy | 424 |
| Mystery | 348 |
| Animation | 234 |
| History | 197 |
| Music | 185 |
| War | 144 |
| Documentary | 110 |
| Western | 82 |
| Foreign | 34 |
| TV Movie | 8 |

Drama was the most frequent genre, while TV Movie was the least frequent.

This frequency check was useful because genre imbalance matters when interpreting standardized binary features.

---

## 6. Removing Movies Without Genres

The notebook removed rows in which all 20 genre indicators were zero:

```python
X = X.loc[X.sum(axis=1) > 0].copy()
```

Results:

| Stage | Number of movies |
|---|---:|
| Original dataset | 4,803 |
| Movies without genre information | 28 |
| Final PCA dataset | 4,775 |

The final matrix used for PCA had **4,775 rows and 20 columns**.

Only rows without any recorded genre were removed. The notebook did not remove individual genre columns.

---

## 7. Feature Standardization

The notebook applied `StandardScaler`:

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

Standardization transforms each feature so that it has approximately:

- Mean = 0
- Standard deviation = 1

The executed output confirmed that all 20 standardized features had means close to zero and standard deviations equal to one.

### Why was standardization used?

The genre features were binary, but their frequencies differed significantly. Standardization gave each genre feature equal initial variance before PCA.

**Important limitation:** This choice can give rare genres a disproportionate influence. For example, `genre_tv_movie` appeared in only 8 movies, but standardization still scales it to unit variance.

---

## 8. Applying Principal Component Analysis

The notebook reduced the 20 standardized genre features to two principal components:

```python
pca = PCA(n_components=2)

X_pca = pca.fit_transform(X_scaled)
```

The dimensionality changed as follows:

| Representation | Shape |
|---|---:|
| Standardized original features | (4,775, 20) |
| PCA representation | (4,775, 2) |

This means that each movie was represented using two new values, `PC1` and `PC2`, instead of its original 20 genre indicators.

### What are principal components?

Principal components are new variables calculated as combinations of the original features.

- **PC1:** the direction that captures the greatest possible variance.
- **PC2:** the direction that captures the greatest remaining variance while being orthogonal to PC1.

PCA is an unsupervised dimensionality-reduction technique. It does not use a target variable or labels to learn a prediction.

---

## 9. Explained Variance

The notebook calculated the percentage of variance explained by each component:

```python
explained_variance = (
    pca.explained_variance_ratio_ * 100
)
```

<text>Results:</text>

| Component | Explained variance |
|---|---:|
| PC1 | 11.33% |
| PC2 | 10.83% |
| **Total** | **22.16%** |

<text>**Interpretation:**</text>

- PC1 captures 11.33% of the variance in the standardized genre data.
- PC2 captures 10.83%.
- Together, the two components capture 22.16%.

The two-dimensional representation therefore provides a simplified view, but it does not preserve most of the variation in the original 20 features.

---

## 10. Creating the PCA DataFrame

The notebook stored the two component values in a DataFrame:

```python
pca_df = pd.DataFrame(
    X_pca,
    columns=["PC1", "PC2"],
    index=X.index
)
```

Each retained movie now has:

- A PC1 coordinate.
- A PC2 coordinate.

The original row index was retained, allowing each PCA observation to remain associated with its corresponding movie row.

---

## 11. Visualizations

The notebook created four visual analyses.

### 11.1 Explained Variance Chart

A bar chart compared the variance explained by PC1 and PC2.

```python
plt.figure(figsize=(6, 4))

plt.bar(["PC1", "PC2"], explained_variance)

plt.title("PCA Explained Variance")
plt.ylabel("Explained Variance (%)")
plt.xlabel("Principal Component")

plt.show()
```

**Purpose:** To show how much of the original data variation each component captures.

### 11.2 Genre Weights in Principal Components

The notebook extracted the PCA component weights:

```python
weights = pd.DataFrame(
    pca.components_.T,
    index=genre_cols,
    columns=["PC1", "PC2"]
)
```

These weights describe how each original genre feature contributes to the two principal components.

The notebook visualized them using a horizontal bar chart.

#### Component weights

| Genre | PC1 | PC2 |
|---|---:|---:|
| Action | -0.114 | 0.400 |
| Adventure | 0.211 | 0.382 |
| Animation | 0.395 | 0.151 |
| Comedy | 0.336 | -0.175 |
| Crime | -0.277 | 0.075 |
| Documentary | 0.019 | -0.052 |
| Drama | -0.199 | -0.373 |
| Family | 0.461 | 0.132 |
| Fantasy | 0.253 | 0.216 |
| Foreign | -0.005 | -0.066 |
| History | -0.089 | -0.135 |
| Horror | -0.173 | 0.167 |
| Music | 0.091 | -0.152 |
| Mystery | -0.240 | 0.113 |
| Romance | 0.091 | -0.349 |
| Science Fiction | 0.009 | 0.342 |
| TV Movie | 0.024 | -0.027 |
| Thriller | -0.403 | 0.307 |
| War | -0.078 | -0.088 |
| Western | -0.003 | -0.002 |

#### Interpretation of PC1

The notebook interpreted PC1 as mainly contrasting:

- Positive side: Family, Animation, and Comedy.
- Negative side: Thriller and Crime.

Family had the largest positive weight (+0.461), while Thriller had the largest negative weight (-0.403).

#### Interpretation of PC2

The notebook interpreted PC2 as mainly contrasting:

- Positive side: Action, Adventure, and Science Fiction.
- Negative side: Drama and Romance.

Action had a weight of +0.400, while Drama had a weight of -0.373.

**Note:** The sign of a principal component is mathematically arbitrary. The relative signs and magnitudes within a component are what matter; the positive and negative directions could be reversed without changing the PCA solution.

### 11.3 Movie PCA Scatterplot

The notebook plotted every movie using its PC1 and PC2 coordinates:

```python
plt.scatter(
    pca_df["PC1"],
    pca_df["PC2"],
    alpha=0.4,
    s=15
)
```

The axes were labeled with their explained-variance percentages.

**Purpose:** To visualize how movies are distributed in the two-dimensional PCA space.

The notebook's interpretation was that the points overlap, reflecting the multi-genre nature of movies. A movie can belong to multiple genres, so genre combinations are not necessarily separated into distinct groups.

This plot is an exploratory visualization; it does not establish clusters.

### 11.4 Genre Similarity in PCA Space

The notebook plotted each genre using its PC1 and PC2 component weights and annotated the points with genre names.

It also added horizontal and vertical reference lines at zero.

**Purpose:** To compare genre loading patterns in the two-component space.

Genres with similar directions and nearby loading coordinates can have similar patterns of contribution to the two components. Genres in opposing directions can contribute differently to a component.

However, this two-dimensional view is only a partial representation of relationships in the original 20-dimensional feature space.

---

## 12. Final PCA Insights

The notebook's main interpretations were:

1. **PC1 represents a genre contrast:** Family, Animation, and Comedy contribute positively, while Thriller and Crime contribute negatively.
2. **PC2 represents another genre contrast:** Action, Adventure, and Science Fiction contribute positively, while Drama and Romance contribute negatively.
3. **Movies overlap in PCA space:** This is consistent with movies having multiple genres rather than belonging to only one exclusive category.
4. **Two components provide a simplified view:** PC1 and PC2 together explain 22.16% of the variance, so much of the original information remains outside this two-dimensional representation.

These are exploratory interpretations of genre patterns, not causal conclusions or predictive findings.

---

## 13. Limitations

The notebook documents four main limitations:

### 13.1 Low explained variance

The two principal components retain only **22.16%** of the original variance. Therefore, the scatterplot cannot represent all the information contained in the 20 genre features.

### 13.2 Rare genre influence

Standardization gives every genre feature unit variance. This may increase the relative influence of rare genres, particularly TV Movie, which occurs in only 8 movies.

### 13.3 PCA is linear

PCA identifies linear combinations of the original features. It may not capture more complex, non-linear relationships between genres.

### 13.4 PCA is not clustering or prediction

PCA reduces dimensions and supports visualization. It does not automatically group movies into clusters and does not predict movie ratings, revenue, or other outcomes.

---

## 14. Final Deliverables

Person 8's notebook performs the following work:

- Loaded the feature-engineered TMDB dataset.
- Identified the 20 genre indicator columns automatically.
- Checked missing values and binary feature values.
- Counted genre frequencies.
- Identified and removed 28 movies without recorded genres.
- Standardized the 20 genre features with `StandardScaler`.
- Applied PCA to reduce the feature space from 20 dimensions to 2.
- Calculated explained variance for PC1 and PC2.
- Created a PCA DataFrame containing movie coordinates.
- Extracted and interpreted genre weights for both components.
- Created visualizations for explained variance, component weights, movie positions, and genre loading positions.
- Documented the results and limitations.

**Final result:** PCA transformed 4,775 movies represented by 20 genre features into two principal-component coordinates. PC1 explained 11.33% and PC2 explained 10.83%, for a combined explained variance of 22.16%.

---

## 15. Technical Note About Figure Saving

The notebook contains calls to `plt.savefig(...)` **before** the corresponding `plt.figure(...)` and plotting commands in the visualization cells.

For example:

```python
plt.savefig("../Figures/person8_explained_variance.png")

plt.figure(figsize=(6, 4))
plt.bar(["PC1", "PC2"], explained_variance)
```

Because the save operation occurs before the new chart is created, the saved file may contain a previous or empty figure instead of the intended chart.

The same ordering appears in the component-weights, movie-scatterplot, and genre-similarity visualization cells.

**Recommended correction:** Move each `plt.savefig(...)` call to after the plot has been created and before `plt.show()`:

```python
plt.figure(figsize=(6, 4))
plt.bar(["PC1", "PC2"], explained_variance)

plt.title("PCA Explained Variance")
plt.ylabel("Explained Variance (%)")
plt.xlabel("Principal Component")

plt.savefig(
    "../Figures/person8_explained_variance.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()
```

This is a technical recommendation for saving the intended figures. It is not a change that was already performed in the notebook.

---

## 16. Conclusion

Person 8 applied PCA to explore patterns and similarities among movie genres. Starting with 20 multi-hot encoded genre features, the notebook removed movies without genre information, standardized the remaining features, and reduced the data to two principal components.

The analysis identified broad contrasts between groups of genres and provided two-dimensional visualizations of movies and genre weights. However, because the two components explain only 22.16% of the variance, the visualizations should be interpreted as a simplified overview rather than a complete representation of the original data.

The work provides an exploratory dimensionality-reduction analysis that can support the wider TMDB movie project.
