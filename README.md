# Security Toolkit

A lightweight, defensive Python toolkit for security awareness, HTTP security-header review, and basic log triage.

> **Scope:** This project is intended for authorized defensive assessments, local lab environments, and educational use. It does not exploit vulnerabilities or attempt unauthorized access.

## Features

- **HTTP security-header audit** — reviews a URL's HTTP response for commonly recommended security headers.
- **Password strength estimator** — provides local, heuristic feedback without transmitting or storing passwords.
- **Authentication log triage** — summarizes failed-login events from a supplied local log file.

## Requirements

- Python 3.10+
- `requests` (only required for the HTTP header audit)

## Installation

```bash
git clone https://github.com/YOUR-USERNAME/security-toolkit.git
cd security-toolkit
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Usage

### 1. Review HTTP security headers

Only test systems you own or are explicitly authorized to assess.

```bash
python -m security_toolkit.headers https://example.com
```

### 2. Estimate password strength

The password is processed locally and is not sent over the network.

```bash
python -m security_toolkit.password_audit
```

### 3. Triage authentication logs

Example log format:

```text
2026-01-01 10:00:00 FAILED_LOGIN user=alice ip=192.0.2.10
2026-01-01 10:01:00 FAILED_LOGIN user=bob ip=192.0.2.10
```

Run:

```bash
python -m security_toolkit.log_analyzer sample_auth.log
```

## Development

Run tests with:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
security-toolkit/
├── security_toolkit/
│   ├── __init__.py
│   ├── headers.py
│   ├── password_audit.py
│   └── log_analyzer.py
├── tests/
│   └── test_headers.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Security and privacy

- No credentials or scan results are uploaded by this toolkit.
- Password checks run locally.
- HTTP checks make a single ordinary GET request and do not perform exploitation.
- Review output before sharing logs; logs may contain personal or sensitive information.

## License

MIT. See [LICENSE](LICENSE).
