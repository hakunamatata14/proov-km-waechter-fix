# What I checked, and what the agent got wrong

Write this yourself, in your own words. It is the part of the repo that proves the work is yours.

## What the agent got wrong

The code itself had these bugs, and the first read-through of the repo missed or underplayed some of them:

- `wear_percent` used `//` (whole-number division). 14,900 of 15,000 km became 0% instead of 99.3%, so a nearly worn car was never flagged. The tests failed on exactly this.
- A car with no `last_service_km` was treated as "last serviced at 0 km", so a 92,000 km car looked fully worn and was flagged. The fleet report crashed on the same car with a `KeyError`.
- The average wear in `fleet_report.py` also used `//`, and it divided by the number of cars, so an empty fleet would crash with a divide-by-zero error. The printed average was cut to a whole number as well.
- The quiet bug no test caught: `MILES_PER_KM = 1.609` in `fleet_utils.py`. That is the miles-to-km factor, so 100 km printed as 160.9 miles instead of about 62.1. A comment next to it said "do not touch", which protected a wrong number. Only `verify.py` noticed it.

What the agent got wrong along the way: my first edit attempt was rejected, and my first two test-file writes failed because I left out the file path. I only knew they failed because the tool said so, so I wrote them again and re-ran everything. I also first described "missing reading means not flagged" as if it were obvious. It is a decision (an unknown car is not flagged, and it is left out of the average), and it has a downside: a car with missing data can hide a real problem.

## What I checked before I accepted its work

- I ran `python3 -m pytest -q` before the changes (3 failed) and after them.
- I added tests that pin the rules: `SERVICE_INTERVAL_KM == 15000` and `WARN_AT_PERCENT == 80`.
- I added boundary tests: 11,999 km since service is not flagged, 12,000 km (exactly 80%) is flagged, and 12,001 km is flagged. This shows the 80% rule works at the edge.
- The wear test checks that 14,900 of 15,000 km gives about 99.33%.
- I ran `python3 verify.py`, which checks that `settings.cfg` still says 15000 and 80.
- I did not edit `settings.cfg` or `fleet_history.csv`, and I checked `git status` and `git diff` to confirm.

## What the data actually said

I compared the 26 cars that broke down with the 94 that did not, column by column (`python3 analyze.py`):

- `km_since_service` is the strongest indicator. Cars that broke down averaged about 11,678 km since their last service, against about 7,261 km for the others.
- `avg_daily_km` (about 160 against 131) and `load_factor` (about 0.60 against 0.51) also separate the groups, but less strongly.
- `odometer_km` (total mileage) does not separate them: about 53,448 against 53,302 km. `age_years` does not either: about 5.88 against 5.89. The obvious idea that older, higher-mileage cars break down is not supported by this data.

Limitations:

- Only 120 cars, and 26 breakdowns, so the numbers are rough.
- This shows a link, not a cause.
- The 0.5 cut-off for "useful" is my own rule of thumb.
- The risk score is a simple ranking of the three useful columns, not a tested prediction model, and I did not check it on separate data.
- 4 cars have `km_since_service` larger than `odometer_km`, which is impossible, so the data has errors.
- The 6 cars over 15,000 km since service broke down less often than the 12,000 to 15,000 km group. Six cars is too few to trust, but it means "more km since service" does not always mean "more risk".
