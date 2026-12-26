\# IPL Win Predictor - Sprint 2 Model Summary



\## Team Phoenix

ML Development: Shishir M S



\## Model

\- Algorithm: Logistic Regression

\- Learning Type: Supervised Learning

\- Problem Type: Binary Classification



\## Dataset

\- Cleaned Matches: 568

\- Cleaned Deliveries: 134876

\- Supported Teams: 8

\- Matches Used for Modelling: 545

\- Feature Rows: 62923

\- Missing Values: 0



\## Input Features

1\. Batting Team

2\. Bowling Team

3\. City

4\. Target

5\. Runs Left

6\. Balls Left

7\. Wickets Left



\## Preprocessing

\- OneHotEncoder for categorical features

\- StandardScaler for numerical features

\- Scikit-learn Pipeline



\## Training and Evaluation

\- Training Matches: 436

\- Testing Matches: 109

\- Training Split: 80%

\- Testing Split: 20%

\- Match-based splitting using GroupShuffleSplit

\- Verified no match overlap between train and test sets

\- 5-fold GroupKFold cross-validation



\## Model Performance

\- Training Accuracy: 81.8%

\- Testing Accuracy: 73.9%

\- Mean Cross-validation Accuracy: 76.5%

\- Test Log Loss: 0.518

\- Overall Majority Class Baseline: 53.2%



\## Prediction Tests

| Scenario | Batting Win | Bowling Win |

|---|---:|---:|

| Easy Chase | 97.59% | 2.41% |

| Balanced Chase | 72.07% | 27.93% |

| Difficult Chase | 0.84% | 99.16% |

| Very Difficult Chase | 2.21% | 97.79% |



All model sanity tests passed successfully.



\## Saved Model Files

\- ml/pipe.pkl

\- ml/model\_columns.json



\## Limitations

\- Trained on historical IPL data.

\- Supports eight selected IPL franchises.

\- Excludes DLS-affected and abnormal matches.

\- Accuracy is measured at the delivery-row level.

\- Probability calibration and detailed match edge cases

&#x20; require further evaluation in Sprint 3.



\## Conclusion

The Logistic Regression model achieved a mean grouped

cross-validation accuracy of 76.5%. The trained model

is ready for backend integration and further testing.

