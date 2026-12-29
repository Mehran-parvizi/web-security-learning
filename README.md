# Web Application Security Portfolio

Hands-on security testing in authorized training environments. Every writeup includes the raw HTTP request/response, root cause, impact and remediation — so anyone can reproduce it.

**15 labs solved · Burp Suite · Kali Linux · Python**

| # | Lab | Vulnerability | Severity | Evidence |
|---|---|---|---|---|
| 1 | Unprotected Admin Functionality | Broken Access Control | 9.8 Critical | [Writeup](portswigger-labs/01-unprotected-admin-functionality.md) |
| 2 | Username Enumeration via Different Responses | Authentication | 5.3 Medium | [Writeup](portswigger-labs/02-username-enumeration.md) |
| 3 | User ID Controlled by Request Parameter | IDOR | 6.5 Medium | [Writeup](portswigger-labs/03-user-id-controlled-by-parameter.md) |
| 4 | Username Enumeration via Subtly Different Responses | Authentication | 5.3 Medium | [Writeup](portswigger-labs/04-username-enumeration-subtle-responses.md) |
| 5 | Username Enumeration via Response Timing | Timing Side Channel | 5.3 Medium | [Writeup](portswigger-labs/05-username-enumeration-response-timing.md) |
| 6 | Reflected XSS in HTML Context | Cross-Site Scripting | 6.1 Medium | [Writeup](portswigger-labs/06-reflected-xss-html-context.md) |
| 7 | Stored XSS in HTML Context | Cross-Site Scripting | 6.1 Medium | [Writeup](portswigger-labs/07-stored-xss-html-context.md) |
| 8 | SQL Injection in WHERE Clause | SQL Injection | 7.5 High | [Writeup](portswigger-labs/08-sqli-where-clause-hidden-data.md) |
| 9 | SQL Injection — Login Bypass | SQL Injection | 9.1 Critical | [Writeup](portswigger-labs/09-sqli-login-bypass.md) |
| 10 | CSRF with No Defenses | Cross-Site Request Forgery | 6.5 Medium | [Writeup](portswigger-labs/10-csrf-no-defenses.md) |
| 11 | SSRF Against the Local Server | Server-Side Request Forgery | 9.1 Critical | [Writeup](portswigger-labs/11-ssrf-basic-local-server.md) |
| 12 | RCE via Web Shell Upload | File Upload | 8.8 High | [Writeup](portswigger-labs/12-file-upload-rce-web-shell.md) |
| 13 | OS Command Injection — Simple Case | OS Command Injection | 9.8 Critical | [Writeup](portswigger-labs/13-os-command-injection-simple.md) |
| 14 | DOM XSS in document.write Sink | DOM-based XSS | 6.1 Medium | [Writeup](portswigger-labs/14-dom-xss-document-write.md) |
| 15 | Excessive Trust in Client-Side Controls | Business Logic | 7.5 High | [Writeup](portswigger-labs/15-business-logic-client-side-controls.md) |
| 16 | RCE via Polyglot Web Shell Upload | File Upload | 8.8 High | [Writeup](portswigger-labs/16-file-upload-polyglot-web-shell.md) |
| 17 | JWT Algorithm Confusion (No Exposed Key) | JWT | 9.1 Critical | [Writeup](portswigger-labs/17-jwt-algorithm-confusion.md) |\
| 18 | SSTI in an Unknown Language (Handlebars) | Server-Side Template Injection | 9.8 Critical | [Writeup](portswigger-labs/18-ssti-handlebars.md) |

## Skills demonstrated

- **Access control:** IDOR, missing server-side authorization, vertical privilege escalation
- **Authentication:** username enumeration via response body, status code and timing
- **Tooling:** Burp Suite Repeater & Intruder, manual HTTP analysis, Kali Linux
- **Reporting:** CVSS scoring, root-cause analysis, remediation, evidence redaction

## Repository structure

- `portswigger-labs/` — one writeup per lab
- `tools/` — Python scripts used during testing
- `evidence/` — screenshots of requests, responses and lab confirmations

## Scope and ethics

All testing was performed in intentionally vulnerable PortSwigger training environments. No real-world targets were tested. Session cookies, API keys and passwords are redacted.

## Disclaimer

This repository documents ongoing training and skill development. Lab solutions are not presented as real-world vulnerability discoveries.
