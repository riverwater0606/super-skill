# Security Policy

## Supported Versions

Security fixes target the latest release candidate or stable release.

## Reporting

Report security issues privately to the maintainer before opening a public issue.
Include:

- affected file or workflow
- reproduction steps
- expected impact
- suggested mitigation, if known

## Security Expectations

Super Skill must not:

- request credentials or tokens
- read private key, browser session, or cloud credential files
- send local user data to external services
- install packages without explicit user approval
- widen remote mutation permissions
- claim that any workflow is perfectly safe or risk-free

Approval behavior is controlled by `SKILL.md`. Any change that modifies
side-effect gates or trust boundaries needs maintainer review and the full
verification suite.
