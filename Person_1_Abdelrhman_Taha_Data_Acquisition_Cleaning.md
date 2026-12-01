# Movie Ratings Prediction & Insights — Person 1 Report

## Data Acquisition & Data Cleaning

**Contributor:** Abdelrhman Taha  
**Dataset:** TMDB 5000 Movie Dataset (Kaggle)  
**Deliverable:** `tmdb_movies_master_cleaned.csv`

---

## 1. Role and Objective

Abdelrhman Taha was responsible for acquiring the source data, inspecting its structure and quality, investigating data-quality issues, applying the agreed cleaning transformations, merging the movies and credits datasets, validating the result, and exporting a shared master dataset for the remaining team members.

The objective was to prepare a consistent dataset while preserving movie records and avoiding unsupported assumptions or unnecessary deletions.

## 2. Source Files

The project used two CSV files:

- `tmdb_5000_movies.csv`
- `tmdb_5000_credits.csv`

The movies file contains the movie-level information. The credits file contains cast and crew information.

## 3. Loading and Initial Inspection

Both files were loaded into pandas DataFrames.

| Dataset | Initial rows | Initial columns |
|---|---:|---:|
| Movies | 4,803 | 20 |
| Credits | 4,803 | 4 |

### Movies columns

`budget`, `genres`, `homepage`, `id`, `keywords`, `original_language`, `original_title`, `overview`, `popularity`, `production_companies`, `production_countries`, `release_date`, `revenue`, `runtime`, `spoken_languages`, `status`, `tagline`, `title`, `vote_average`, `vote_count`.

### Credits columns

`movie_id`, `title`, `cast`, `crew`.

Initial inspection included checking DataFrame dimensions, previewing records, inspecting column data types, and reviewing non-null counts.

## 4. Data Quality Investigation

### 4.1 Missing values in the Movies dataset

| Column | Missing count | Missing percentage |
|---|---:|---:|
| `homepage` | 3,091 | 64.36% |
| `tagline` | 844 | 17.57% |
| `overview` | 3 | 0.06% |
| `runtime` | 2 | 0.04% |
| `release_date` | 1 | 0.02% |
| Other columns | 0 | 0% |

The credits dataset initially had no missing values in its four columns.

### 4.2 Duplicate records

- Full duplicate rows in Movies: **0**
- Full duplicate rows in Credits: **0**

No full-row duplicates were detected in either source dataset.

### 4.3 Identifier validation

The movie identifiers were checked for uniqueness:

- `movies.id`: 4,803 unique IDs; no duplicated IDs.
- `credits.movie_id`: 4,803 unique IDs; no duplicated IDs.

The IDs were also compared between the two datasets:

- Movies IDs without a matching credits ID: **0**
- Credits IDs without a matching movies ID: **0**

This supported the expectation of a one-to-one merge.

### 4.4 Budget and revenue investigation

Zero values were investigated because they may represent unavailable or unreported financial information rather than genuine amounts.

| Variable | Zero count | Percentage |
|---|---:|---:|
| `budget` | 1,037 | 21.59% |
| `revenue` | 1,427 | 29.71% |

The records were not deleted. Zero values in these financial columns were subsequently treated as missing values (`NaN`) in the cleaned dataset.

### 4.5 Runtime investigation

Initial runtime summary:

| Statistic | Value (minutes) |
|---|---:|
| Count (non-missing) | 4,801 |
| Mean | 106.88 |
| Standard deviation | 22.61 |
| Minimum | 0 |
| 25th percentile | 94 |
| Median | 103 |
| 75th percentile | 118 |
| Maximum | 338 |

- Initial missing runtime values: **2**
- Zero runtime values: **35**
- Negative runtime values: **0**

Zero runtime values were treated as unknown/unusable duration values and converted to missing values. The two originally missing values were retained as missing.

After the transformation, the runtime column had **37 missing values** (35 zeros converted to missing plus the original 2 missing values).

The maximum runtime of 338 minutes was not automatically removed because an unusually long runtime is not, by itself, proof of an invalid record.

### 4.6 Rating investigation

| Variable | Count | Mean | Standard deviation | Minimum | Median | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| `vote_average` | 4,803 | 6.09 | 1.19 | 0 | 6.2 | 10 |
| `vote_count` | 4,803 | 690.22 | 1,234.59 | 0 | 235 | 13,752 |

Additional checks:

- Ratings below 0: **0**
- Ratings above 10: **0**
- Negative vote counts: **0**
- Movies with zero vote count: **62**
- Movies with zero average rating: **63**

A rating inconsistency was identified for **Sparkler** (ID 219716): `vote_average = 0.0` while `vote_count = 1`. This record was investigated and retained in the master dataset. It should be considered carefully in later rating analyses.

Movies with no votes or zero ratings were not removed from the master dataset. Analysts may apply an appropriate filter for specific rating analyses.

### 4.7 Release-date investigation

- Initial data type: string (`str`)
- Missing release dates: **1**

The release-date column was converted to pandas datetime using `errors='coerce'`. The missing date was preserved as missing rather than imputed.

### 4.8 Investigation of text fields

Missing values were identified in `homepage`, `tagline`, and `overview`. These fields were retained without artificial text imputation or record deletion because they were not essential to the core statistical analyses planned for this project.

## 5. Cleaning Decisions and Transformations

Cleaning was applied to a copy of the original Movies DataFrame (`movies_clean`) to preserve the original source DataFrame.

### 5.1 Budget

- Original zero budget values: **1,037** (21.59%).
- Transformation: replace `0` with `NaN`.
- No movies were deleted as a result of this operation.

### 5.2 Revenue

- Original zero revenue values: **1,427** (29.71%).
- Transformation: replace `0` with `NaN`.
- No movies were deleted as a result of this operation.

### 5.3 Runtime

- Transformation: replace runtime values equal to `0` with `NaN`.
- Existing missing values were preserved.
- Final missing runtime count: **37**.
- No movies were deleted.

### 5.4 Release date

- Transformation: convert `release_date` to datetime using pandas `to_datetime` and `errors='coerce'`.
- Final data type observed: `datetime64[us]`.
- The single missing release date was preserved.

### 5.5 Text fields

Missing values in `homepage`, `tagline`, and `overview` were retained. No records were deleted and no artificial text values were introduced.

### 5.6 Ratings

Rating fields were investigated but not altered as part of Person 1's cleaning transformations. Zero-vote/zero-rating movies were retained in the master dataset for later analysis-specific filtering.

## 6. Cleaning Validation

After cleaning, the Movies dataset was validated:

| Validation | Result |
|---|---:|
| Rows | 4,803 |
| Columns | 20 |
| Full duplicate rows | 0 |
| Missing budget | 1,037 |
| Missing revenue | 1,427 |
| Missing runtime | 37 |
| Missing release date | 1 |
| Missing homepage | 3,091 |
| Missing tagline | 844 |
| Missing overview | 3 |
| Remaining zero budget | 0 |
| Remaining zero revenue | 0 |
| Remaining zero runtime | 0 |

The transformations did not change the number of movie records.

## 7. Merging the Datasets

The cleaned Movies dataset was merged with the Credits dataset using:

- Movies key: `id`
- Credits key: `movie_id`

A left merge was used to preserve all movies. The merge was validated as one-to-one (`validate='one_to_one'`). The redundant credits `title` column was dropped before merging because the Movies dataset already contained a title column.

### Merge results

| Dataset | Rows | Columns |
|---|---:|---:|
| Cleaned Movies | 4,803 | 20 |
| Original Credits | 4,803 | 4 |
| Merged dataset before removing redundant ID | 4,803 | 23 |
| Final master after removing redundant `movie_id` | 4,803 | 22 |

The `movie_id` column was removed after validation because the master dataset already contained `id`.

### Merge validation

- Master dataset rows: **4,803**
- Unique `id` values: **4,803**
- Duplicate `id` values: **0**
- Missing cast records after merge: **0**
- Missing crew records after merge: **0**

The merge preserved all records and produced no missing credits matches.

## 8. Final Master Dataset

### Final dimensions

**4,803 rows × 22 columns**

### Final columns

1. `budget`
2. `genres`
3. `homepage`
4. `id`
5. `keywords`
6. `original_language`
7. `original_title`
8. `overview`
9. `popularity`
10. `production_companies`
11. `production_countries`
12. `release_date`
13. `revenue`
14. `runtime`
15. `spoken_languages`
16. `status`
17. `tagline`
18. `title`
19. `vote_average`
20. `vote_count`
21. `cast`
22. `crew`

### Final data status

| Variable / validation | Final status |
|---|---|
| `budget` | Zero values converted to missing (`NaN`); 1,037 missing values |
| `revenue` | Zero values converted to missing (`NaN`); 1,427 missing values |
| `runtime` | Zero values converted to missing (`NaN`); 37 missing values total |
| `release_date` | Converted to datetime; 1 missing value |
| `homepage` | 3,091 missing values retained |
| `tagline` | 844 missing values retained |
| `overview` | 3 missing values retained |
| Ratings | Retained; no out-of-range ratings or negative vote counts detected |
| Movies IDs | Unique; 4,803 unique IDs |
| Cast / crew | No missing matches after merge |
| Duplicate records | None detected in the original datasets or final ID validation |
| Final row count | 4,803 |
| Final column count | 22 |

## 9. Exporting and Verifying the Dataset

The final dataset was exported as:

`tmdb_movies_master_cleaned.csv`

Destination:

`data/processed/tmdb_movies_master_cleaned.csv`

The processed directory was created if it did not already exist. The export was then reloaded to verify that the file exists and that the exported dimensions were correct.

### Export verification

- File exists: **True**
- Exported dataset shape: **(4803, 22)**
- Preview of exported records: successfully displayed

The export was verified successfully.

## 10. Deliverable for the Other Team Members

The shared master dataset is:

**`tmdb_movies_master_cleaned.csv`**

All remaining team members should use this processed file as their starting point rather than repeating the original data acquisition and cleaning steps.

## 11. Scope and Limitations of Person 1's Work

Person 1 completed initial data acquisition, quality investigation, cleaning of selected problematic numeric values, date conversion, merging, validation, and export.

The following were **not** performed as part of Person 1's preprocessing deliverable and remain available for later project stages:

- Parsing JSON-like columns such as `genres`, `keywords`, `cast`, and `crew` into analytical features.
- Genre encoding and feature engineering.
- Creating profit, ROI, release-year, or release-month features.
- Exploratory data analysis and visualizations.
- Feature selection.
- Probability analysis.
- Hypothesis testing.
- PCA.
- Modeling or prediction.

These should be performed by the relevant project members using the shared master dataset.

## 12. Summary

Abdelrhman Taha completed the Data Acquisition & Data Cleaning role by loading and inspecting both TMDB source datasets, investigating missing values, duplicates, identifiers, financial data, runtime, ratings, and release dates, applying the agreed cleaning transformations, merging Movies and Credits, validating the merged dataset, and exporting the verified master CSV.

**Final result: 4,803 movies × 22 columns, saved and verified as `tmdb_movies_master_cleaned.csv`.**
