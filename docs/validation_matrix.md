# Frontend Validation Matrix – Sprint 2

**Project:** IPL Win Predictor
**Team:** Phoenix
**Member:** Dhanush
**Sprint:** Sprint 2

| Test ID | Test Scenario       | Input                         | Expected Result | Status |
| ------- | ------------------- | ----------------------------- | --------------- | ------ |
| TC01    | Same teams          | Same batting and bowling team | Error displayed | PASS   |
| TC02    | Score equals target | Score 180, target 180         | Error displayed | PASS   |
| TC03    | Invalid overs       | 12.6                          | Error displayed | PASS   |
| TC04    | Overs exceed limit  | 20.1                          | Error displayed | PASS   |
| TC05    | Invalid wickets     | Wickets 11, overs 12.3        | Error displayed | PASS   |
| TC06    | Blank overs         | Empty overs                   | Error displayed | PASS   |

## Backend Integration

- Cities API: Successful
- Prediction API: Successful
- Actual ML prediction: Successful
- CORS integration: Successful

## Prediction Test

Batting Team: Mumbai Indians
Bowling Team: Chennai Super Kings
City: Mumbai

Target: 180
Current Score: 100
Overs: 12.3
Wickets Lost: 3

Actual Output:

- Mumbai Indians: 51.4%
- Chennai Super Kings: 48.6%

## Backend Automated Tests

Total Tests: 5
Passed: 5
Failed: 0

Result: All backend tests passed.
