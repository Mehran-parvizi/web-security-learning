# Stored Cross-Site Scripting in HTML Context

## Training Environment

- **Platform:** PortSwigger Web Security Academy
- **Lab:** Stored XSS into HTML context with nothing encoded
- **Difficulty:** Apprentice
- **Category:** Cross-Site Scripting
- **Vulnerability:** Stored XSS
- **Status:** Solved

**Lab URL:** https://portswigger.net/web-security/cross-site-scripting/stored/lab-html-context-nothing-encoded

**CVSS 3.1:** `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` — **6.1 Medium**

**Evidence:** [request](../evidence/lab-07-request.png)

> This report documents testing in an intentionally vulnerable training environment. It is not a real-world bug bounty finding.

---

## 1. Summary

The blog comment function stores user-supplied input and later renders it into the post page without encoding.

A comment containing `<script>alert(1)</script>` is stored and executed whenever the post is viewed.

---

## 2. Steps to Reproduce

### Step 1: Locate the Comment Form

Open any blog post and scroll to the comment form.

### Step 2: Submit the Payload

Fill the required fields and set the comment to:

    <script>alert(1)</script>

Submit the form. The request is:

    POST /post/comment HTTP/2
    Content-Type: application/x-www-form-urlencoded

    csrf=...&postId=...&comment=<script>alert(1)</script>&name=test&email=test@example.com&website=

### Step 3: View the Post

Reload the post. The stored comment is rendered unencoded:

    <p><script>alert(1)</script></p>

The script executes and the lab is solved.

---

## 3. Expected Behavior

Stored user input should be output-encoded before being rendered into the page.

---

## 4. Observed Behavior

The comment is stored and rendered verbatim. The script executes on every view of the post.

---

## 5. Security Impact

### Confirmed Impact

An attacker can store JavaScript that executes for every visitor of the affected post.

### Potential Impact

Stored XSS can be used to steal session cookies, perform actions as the victim, deface the page, or redirect users to malicious sites.

---

## 6. Root Cause

The application stores user-controlled input and renders it into the HTML response without context-aware output encoding.

---

## 7. Remediation

1. Apply context-aware output encoding to all stored user input.
2. If rich text is required, sanitize HTML with an allowlist.
3. Deploy a Content Security Policy as defense in depth.
4. Validate and limit input length and content.

---

## 8. Tools Used

- Burp Suite Community Edition
- Burp Repeater
- Web Browser
- PortSwigger Web Security Academy

---

## 9. Key Takeaways

- Stored XSS persists and affects every viewer of the page.
- Output encoding must be applied when data is rendered, not only when it is received.
- Stored XSS is often more severe than reflected XSS because no victim interaction with a crafted URL is required.

---

## 10. References

- [PortSwigger: Cross-Site Scripting](https://portswigger.net/web-security/cross-site-scripting)
- [OWASP: XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
