# Reflected Cross-Site Scripting in HTML Context

## Training Environment

- **Platform:** PortSwigger Web Security Academy
- **Lab:** Reflected XSS into HTML context with nothing encoded
- **Difficulty:** Apprentice
- **Category:** Cross-Site Scripting
- **Vulnerability:** Reflected XSS
- **Status:** Solved

**Lab URL:** https://portswigger.net/web-security/cross-site-scripting/reflected/lab-html-context-nothing-encoded

**CVSS 3.1:** `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` — **6.1 Medium**

**Evidence:** [request](../evidence/lab-06-request.png)

> This report documents testing in an intentionally vulnerable training environment. It is not a real-world bug bounty finding.

---

## 1. Summary

The search function reflects the user-supplied `search` parameter directly into the HTML response without encoding.

Supplying a value containing HTML/JavaScript causes it to be rendered and executed by the browser.

During testing, the payload `<script>alert(1)</script>` was reflected unencoded and executed, solving the lab.

---

## 2. Steps to Reproduce

### Step 1: Locate the Reflection

Search for a test string on the home page.

The response contains the search term inside the results heading.

### Step 2: Capture the Request

Using Burp Suite, capture the search request:

~~~http
GET /?search=test HTTP/2
Host: <lab-host>
~~~

### Step 3: Inject the Payload

Send the request to Burp Repeater and replace the search value:

~~~http
GET /?search=<script>alert(1)</script> HTTP/2
~~~

### Step 4: Verify Execution

The response contains the payload unencoded:

~~~html
<h1>0 search results for '<script>alert(1)</script>'</h1>
~~~

The browser executes the script and the lab displays the solved confirmation.

---

## 3. Expected Behavior

User-supplied input should be output-encoded according to the context in which it is rendered.

HTML special characters should be escaped so that input is treated as text, not markup.

---

## 4. Observed Behavior

The `search` parameter is reflected verbatim into the HTML response.

The `<script>` tag is not encoded and is executed by the browser.

---

## 5. Security Impact

### Confirmed Impact

An attacker can execute arbitrary JavaScript in a victim's browser by crafting a URL with a malicious `search` parameter.

### Potential Impact

Reflected XSS can be used to steal session cookies, perform actions as the victim, redirect to malicious sites, or modify page content.

---

## 6. Root Cause

The application inserts user-controlled input into the HTML response without context-aware output encoding.

---

## 7. Remediation

1. Apply context-aware output encoding to all user-supplied data.
2. Escape HTML special characters (`<`, `>`, `&`, `"`, `'`).
3. Use a templating engine with auto-escaping enabled.
4. Deploy a Content Security Policy as defense in depth.
5. Validate and sanitize input where appropriate.

---

## 8. Tools Used

- Burp Suite Community Edition
- Burp Repeater
- Web Browser
- PortSwigger Web Security Academy

---

## 9. Key Takeaways

- Reflected input must be encoded before being placed in HTML.
- A single unencoded reflection is enough for XSS.
- Context matters: HTML, attribute, JavaScript and URL contexts need different encoding.
- CSP reduces impact but does not fix the root cause.

---

## 10. References

- [PortSwigger: Cross-Site Scripting](https://portswigger.net/web-security/cross-site-scripting)
- [OWASP: XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
