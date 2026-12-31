# KM-Wächter – Fleet Maintenance System

## Project Overview

KM-Wächter is a Python-based fleet maintenance system that monitors vehicle service intervals, calculates vehicle wear, generates fleet reports, and identifies vehicles that may need maintenance.

This project was developed as part of **IBM Bobathon 2026 – AI-Assisted Code Modernization**.

## Problems Identified and Fixed

- Integer division incorrectly rounded partial vehicle wear down to zero.
- Missing service readings were not handled safely.
- Fleet reports could fail when service readings were missing.
- Average wear calculations lost decimal precision.
- Empty fleets could cause division-by-zero errors.
- Kilometres-to-miles conversion used an incorrect factor.
- The fleet risk analysis script was incomplete.

## Improvements Implemented

- Corrected wear calculations using floating-point division.
- Added safe handling for missing service readings.
- Improved fleet report calculations.
- Added support for empty fleet reports.
- Corrected kilometres-to-miles conversion.
- Completed fleet breakdown-risk analysis.
- Added automated tests for important scenarios.
- Documented modernization changes and maintenance rules.

## Maintenance Rules

| Setting | Value |
|---|---:|
| Service interval | 15,000 km |
| Maintenance warning threshold | 80% |
| Warning distance | 12,000 km |

The original maintenance rules were preserved during modernization.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/hakunamatata14/proov-km-waechter-fix.git
cd proov-km-waechter-fix
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install pytest pandas
```

## Running the Project

### Run automated tests

```bash
python3 -m pytest -q
```

### Run acceptance checks

```bash
python3 verify.py
```

### Run fleet breakdown-risk analysis

```bash
python3 analyze.py
```

## Validation Results

The project was tested after the modernization changes.

| Validation | Result |
|---|---:|
| Automated pytest tests | 16 passed |
| Acceptance checks | 11/11 passed |
| Wear calculation | Fixed |
| Missing service readings | Handled |
| Empty fleet reports | Supported |
| Kilometres-to-miles conversion | Corrected |

## Dataset and Analysis

The fleet analysis uses a dataset containing 120 vehicle records.

The analysis identified:
- 26 vehicles with breakdown records.
- 94 vehicles without breakdown records.
- Four records with inconsistent service-distance values requiring data-quality attention.

The analysis examines indicators such as:
- Kilometres since last service.
- Average daily kilometres.
- Vehicle load factor.

Risk scores are heuristic indicators for prioritising inspection. They are not validated predictions of future breakdowns.

## Important Limitations

- Risk rankings are based on available dataset indicators and should not be treated as guaranteed breakdown predictions.
- Inconsistent source records may affect analysis quality.
- The system supports maintenance monitoring; it does not replace professional vehicle inspections.

## AI-Assisted Code Modernization

AI assistance was used during the modernization process to help identify code issues, improve calculations, handle edge cases, and support testing.

The resulting changes were checked using automated tests and project acceptance checks.

## Author

**Vinayak Dhayalkar**

GitHub: [hakunamatata14](https://github.com/hakunamatata14)

## Repository

[https://github.com/hakunamatata14/proov-km-waechter-fix](https://github.com/hakunamatata14/proov-km-waechter-fix)
