# Contributing

Thank you for considering a contribution.

1. Check existing issues and describe the problem or requested change.
2. If you plan a substantial feature, discuss its scope before implementing it.
3. Fork the repository, make a focused branch, and keep changes small enough to review.
4. Run `python -m unittest discover -s tests -v` locally.
5. Open a pull request with the reason, the change, validation steps, and limitations.

New behavior should include an appropriate test when possible. Tests must not depend on personal credentials, a microphone, or paid API calls. Keep local commands deterministic; do not execute arbitrary AI-generated shell commands. Document any new external data transmission before enabling it.

Use clear, respectful communication. Do not include API keys, account details, personal recordings or other sensitive data in issues or pull requests.
