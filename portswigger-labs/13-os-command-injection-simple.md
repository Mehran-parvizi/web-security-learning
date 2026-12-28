# OS Command Injection — Simple Case

## Training Environment

- **Platform:** PortSwigger Web Security Academy
- **Lab:** OS command injection, simple case
- **Difficulty:** Apprentice
- **Category:** OS Command Injection
- **Vulnerability:** OS Command Injection
- **Status:** Solved

**Lab URL:** https://portswigger.net/web-security/os-command-injection/lab-simple

**CVSS 3.1:** `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` — **9.8 Critical**

**Evidence:** [request](../evidence/lab-13-request.png)

> This report documents testing in an intentionally vulnerable training environment. It is not a real-world bug bounty finding.

---

## 1. Summary

The stock check feature passes the `productId` and `storeId` parameters to a shell command.

The parameters are not sanitized, allowing additional commands to be injected.

Supplying `1; whoami` in `productId` executes the `whoami` command and returns its output.

---

## 2. Steps to Reproduce

### Step 1: Capture the Stock Check Request

On a product page, use the stock check feature and capture the request:

    POST /stock HTTP/2
    Content-Type: application/x-www-form-urlencoded

    productId=1&storeId=1

### Step 2: Inject a Command

Send the request to Burp Repeater and modify `productId`:

    productId=1; whoami&storeId=1

### Step 3: Verify the Result

The response contains the output of the `whoami` command.

The lab displays the solved confirmation.

---

## 3. Expected Behavior

User input should be passed to the command as data, not interpreted by the shell.

---

## 4. Observed Behavior

The injected command is executed by the server and its output is returned in the response.

---

## 5. Security Impact

### Confirmed Impact

An attacker can execute arbitrary operating system commands on the server.

### Potential Impact

Full server compromise, data theft, and lateral movement.

---

## 6. Root Cause

User-controlled input is concatenated into a shell command without sanitization or safe API usage.

---

## 7. Remediation

1. Avoid calling a shell; use language APIs that take arguments as a list.
2. Validate input against a strict allowlist.
3. Run the service with least privilege.
4. Escape shell metacharacters if a shell must be used.

---

## 8. Tools Used

- Burp Suite Community Edition
- Burp Repeater
- Web Browser
- PortSwigger Web Security Academy

---

## 9. Key Takeaways

- Shell metacharacters such as `;`, `|`, `&&` allow command chaining.
- Command output is often reflected in the response.
- The safest fix is to avoid the shell entirely.
- Least privilege limits the impact of command injection.

---

## 10. References

- [PortSwigger: OS Command Injection](https://portswigger.net/web-security/os-command-injection)
- [OWASP: Command Injection](https://owasp.org/www-community/attacks/Command_Injection)
