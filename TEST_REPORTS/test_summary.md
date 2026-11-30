# Test execution summary: 20-case suite

| Field | Actual result |
| --- | --- |
| Run date and timezone | 2026-11-30, Asia/Singapore |
| Browser | Google Chrome, headless |
| Python | 3.15.0 |
| Selenium | 4.54.0 |
| Pytest | 9.2.0 |
| Total collected | 20 |
| Passed | 20 |
| Failed | 0 |
| Skipped | 0 |
| Pass rate | 100% (20 / 20) |
| Run duration | 133.03 seconds |
| HTML report | `test_report.html` |
| Screenshot evidence | 20 PASS images in `../SCREENSHOTS/`; one per case |

## Observations

All 20 selected cases passed in the final full run. The screenshots were captured after each case's assertions, after document load, and after a 1.5-second visual pause. TC-OVR-001 scrolls the verified subtotal, tax, and total into view before its screenshot. The test case catalog records the actual result and matching screenshot filename for each case.

No confirmed SauceDemo application defect was found in this run. The bug report remains empty. A passing test supports only the behavior checked by that case; this 20-case suite leaves other scenarios untested.

## Submission limitation

The supplied guidelines require at least 50 automated cases and 40 documented cases. This 20-case version follows the requested smaller scope and falls below those minimums. It may lose points unless the instructor approves the smaller count.
