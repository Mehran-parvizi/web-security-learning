# DOM-Based XSS in document.write Sink

## Training Environment

- **Platform:** PortSwigger Web Security Academy
- **Lab:** DOM XSS in document.write sink using source location.search
- **Difficulty:** Apprentice
- **Category:** Cross-Site Scripting
- **Vulnerability:** DOM-based XSS
- **Status:** Solved

**Lab URL:** https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink

**CVSS 3.1:** `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` — **6.1 Medium**

**Evidence:** [request](../evidence/lab-14-request.png)

> This report documents testing in an intentionally vulnerable training environment. It is not a real-world bug bounty finding.

---

## 1. Summary

The search page reads the `search` parameter from `location.search` and writes it into the page using `document.write`.

The value is not encoded, so it is interpreted as HTML.

Supplying `"><svg onload=alert(1)>` breaks out of the attribute and executes JavaScript.

---

## 2. Steps to Reproduce

### Step 1: Inspect the Page Source

Search for a test string and view the page source.

The script reads `location.search` and passes it to `document.write`:

    document.write('<img src="/resources/images/tracker.gif?searchTerms=' + query + '">');

### Step 2: Inject the Payload

Navigate to:

    /?search="><svg onload=alert(1)>

### Step 3: Verify Execution

The payload breaks out of the `src` attribute and the `svg` element is created.

The `onload` handler executes and the lab is solved.

---

## 3. Expected Behavior

Data from `location.search` should be encoded before being written into the DOM.

---

## 4. Observed Behavior

The value is written into the page as HTML without encoding, allowing markup injection.

---

## 5. Security Impact

### Confirmed Impact

An attacker can execute JavaScript in the victim's browser through a crafted URL.

### Potential Impact

Session theft, actions as the victim, and page manipulation.

---

## 6. Root Cause

The application uses a dangerous DOM sink (`document.write`) with a client-side source (`location.search`) without encoding.

---

## 7. Remediation

1. Encode data before writing it into the DOM.
2. Prefer safe DOM APIs such as `textContent` over `document.write` and `innerHTML`.
3. Use a Content Security Policy as defense in depth.

---

## 8. Tools Used

- Burp Suite Community Edition
- Web Browser
- PortSwigger Web Security Academy

---

## 9. Key Takeaways

- DOM-based XSS happens entirely in the browser.
- Sources such as `location.search` and sinks such as `document.write` are the key elements.
- Encoding must be applied before the value reaches the sink.
- `textContent` is safer than `innerHTML` and `document.write`.

---

## 10. References

- [PortSwigger: DOM-based XSS](https://portswigger.net/web-security/cross-site-scripting/dom-based)
- [OWASP: DOM-based XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
