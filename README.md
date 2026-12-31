# KM-Wächter – Fleet Maintenance System

## Project Overview

KM-Wächter is a Python-based fleet maintenance system that monitors vehicle service intervals, calculates vehicle wear, and identifies vehicles that may need maintenance.

This project was completed as part of IBM Bobathon 2026 – AI-Assisted Code Modernization.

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

## Maintenance Rules

| Setting | Value |
|---|---:|
| Service interval | 15,000 km |
| Maintenance warning | 80% |
| Warning distance | 12,000 km |

The original maintenance rules were preserved.

## Installation

Clone the repository:

```bash
git clone https://github.com/hakunamatata14/proov-km-waechter-fix.git
cd proov-km-waechter-fix
