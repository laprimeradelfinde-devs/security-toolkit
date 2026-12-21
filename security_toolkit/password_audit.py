"""Local, heuristic password-strength feedback; no network access."""
from __future__ import annotations

import getpass
import re


def assess_password(password: str) -> tuple[int, list[str]]:
    score = 0
    advice: list[str] = []

    if len(password) >= 12:
        score += 2
    else:
        advice.append("Use at least 12 characters.")

    checks = [
        (r"[a-z]", "Add lowercase letters."),
        (r"[A-Z]", "Add uppercase letters."),
        (r"\d", "Add numbers."),
        (r"[^A-Za-z0-9]", "Add symbols."),
    ]
    for pattern, suggestion in checks:
        if re.search(pattern, password):
            score += 1
        else:
            advice.append(suggestion)

    if len(set(password)) < max(1, len(password) // 2):
        score = max(0, score - 1)
        advice.append("Avoid repeated characters.")

    return min(score, 5), advice


def main() -> None:
    password = getpass.getpass("Enter a password to evaluate locally: ")
    score, advice = assess_password(password)
    labels = ["Very weak", "Weak", "Fair", "Good", "Strong", "Very strong"]
    print(f"Estimated strength: {labels[score]} ({score}/5)")
    for item in advice:
        print(f"- {item}")
    print("This heuristic is educational and is not a substitute for breach checks or a password manager.")


if __name__ == "__main__":
    main()
