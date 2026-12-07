# Third-Party Dependency Vulnerability Analysis

## Overview

This project uses a simple Python reading-list application to demonstrate how third-party libraries can introduce security vulnerabilities. The application uses Flask, Jinja2, and Requests.

The goal is to identify vulnerable dependencies using pip-audit, update the affected packages, and scan them again.

The original dependencies are intentionally vulnerable and are for educational purposes only.

## Project Files

- app.py - Python reading-list application
- requirements.txt - Original vulnerable dependencies
- requirements-fixed.txt - Updated dependencies
- scan-before.txt - Initial vulnerability scan
- scan-after.txt - Scan after updating dependencies
- run_lab.py - Automates scanning and testing

## Running the Application

Install the updated dependencies in a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-fixed.txt
.\.venv\Scripts\python.exe app.py
```

## Vulnerability Scanning

The following commands were used to perform the scans:

```powershell
python run_lab.py before
python run_lab.py after
```

The original scan files must be archived before running the scans again.

## Vulnerabilities Identified

### Flask - CVE-2023-30861

- Severity: High (8.7)
- Installed version: 2.2.4
- Affected versions: Below 2.2.5 and versions 2.3.0 through 2.3.1
- Patched versions: 2.2.5 and 2.3.2

Improper handling of session cookies can allow private information to be exposed through shared caching.

### Requests - CVE-2024-35195

- Severity: Moderate (5.6)
- Installed version: 2.31.0
- Affected versions: Below 2.32.0
- Patched version: 2.32.0

Certificate verification may remain disabled when connections are reused under certain conditions.

### Jinja2 - CVE-2024-56326

- Severity: Moderate (5.4)
- Installed version: 3.1.4
- Affected versions: 3.1.4 and earlier
- Patched version: 3.1.5

A vulnerability involving string formatting can allow an attacker to bypass sandbox restrictions under certain conditions.

## Mitigation

The affected packages were updated to the following versions:

- Flask: 2.2.4 to 3.1.3
- Requests: 2.31.0 to 2.34.2
- Jinja2: 3.1.4 to 3.1.6
- Werkzeug: 2.3.8 to 3.1.9

The original version of Flask also had compatibility issues with Python 3.14. Updating Flask resolved this issue.

## Scan Results

- Initial scan: 29 reported findings across four packages
- Unique package/advisory pairs: 16
- Final scan: No known vulnerabilities found
- Application testing: Passed
- Dependency compatibility check: Passed

This project demonstrates why it is important to regularly check and update third-party dependencies.

## References

- [pip-audit Documentation](https://github.com/pypa/pip-audit)
- [Flask Security Advisory](https://github.com/advisories/GHSA-m2qf-hxjv-5gpq)
- [Requests Security Advisory](https://github.com/advisories/GHSA-9wx4-h78v-vm56)
- [Jinja2 Security Advisory](https://github.com/advisories/GHSA-q2x7-8rv6-6q7h)