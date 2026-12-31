# Employee Attrition Analysis

## Dataset
IBM HR Analytics Employee Attrition & Performance (Kaggle). 1,470 employee records, 35 columns. The source describes the data as fictional.

## Data validation
No missing values, no duplicate rows. Overall attrition is 16.1% (237 leavers).

## Findings
- Overtime: 30.5% attrition for employees working overtime, versus 10.4% for those who don't.
- Job role: Sales Representatives have the highest attrition at 39.8%. Research Directors have the lowest at 2.5%.
- Monthly income: attrition falls steadily with pay, from 28.6% under 3,000 to 8.9% above 10,000.
- Marital status: single employees left at 25.5%, versus 12.5% for married employees.
- Department: Sales 20.6%, Human Resources 19.0%, Research & Development 13.8%.

## Recommendations
1. Review overtime load for Sales Representatives and Laboratory Technicians first, since both roles combine high overtime with high attrition.
2. Check pay competitiveness for the lowest income band, where attrition is highest.
3. Track attrition by role and overtime each quarter, to see whether changes work.

## Limitations
These are associations, not causes. Overtime and attrition may both be driven by a third factor, such as a demanding role. The dataset is also fictional, so the results show method, not real company behavior.