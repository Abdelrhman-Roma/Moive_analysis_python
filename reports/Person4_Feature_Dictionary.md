# Member 4 — Feature Dictionary

Input: `data/processed/tmdb_movies_master_cleaned.csv`

| Feature | Definition |
| --- | --- |
| `release_year` | Calendar year extracted from `release_date`. Blank if the date is missing or invalid. |
| `release_month` | Calendar month from `release_date`, numbered 1 to 12. Blank if the date is missing or invalid. |
| `genre_*` | One column per genre. 1 means the genre is listed for the movie. 0 means it is absent from the list. A movie can have several 1s. |
| `profit` | Reported revenue minus reported budget, in USD. Calculated only when both amounts are at least $1,000. |
| `roi_pct` | Profit divided by reported budget, multiplied by 100. Uses the same eligibility rule as profit. |
| `budget_group` | Low: $1,000 to under $10M. Medium: $10M to under $50M. High: $50M or more. Blank if budget is missing or below $1,000. |

Profit and ROI are estimates based on reported revenue and budget.
When predicting revenue, exclude `profit` and `roi_pct` from the predictors
because both are calculated using revenue itself.
