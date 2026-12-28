# Business Logic Flaw — Excessive Trust in Client-Side Controls

## Training Environment

- **Platform:** PortSwigger Web Security Academy
- **Lab:** Excessive trust in client-side controls
- **Difficulty:** Apprentice
- **Category:** Business Logic Vulnerabilities
- **Vulnerability:** Price Manipulation
- **Status:** Solved

**Lab URL:** https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-excessive-trust-in-client-side-controls

**CVSS 3.1:** `AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N` — **7.5 High**

**Evidence:** [request](../evidence/lab-15-request.png)

> This report documents testing in an intentionally vulnerable training environment. It is not a real-world bug bounty finding.

---

## 1. Summary

The add-to-cart request includes the product price as a client-controlled parameter.

The server trusts the price supplied by the client instead of looking it up from the database.

Modifying the `price` parameter to `0` allows the product to be purchased for free.

---

## 2. Steps to Reproduce

### Step 1: Capture the Add-to-Cart Request

Add a product to the cart and capture the request:

    POST /cart HTTP/2
    Content-Type: application/x-www-form-urlencoded

    productId=1&quantity=1&price=1337

### Step 2: Modify the Price

Send the request to Burp Repeater and change the price:

    productId=1&quantity=1&price=0

### Step 3: Place the Order

Go to the cart and place the order.

The order is accepted at the modified price and the lab is solved.

---

## 3. Expected Behavior

The server should determine the product price from its own database and ignore any client-supplied price.

---

## 4. Observed Behavior

The server accepts the price supplied in the request and uses it for the order total.

---

## 5. Security Impact

### Confirmed Impact

An attacker can purchase products at an arbitrary price, including zero.

### Potential Impact

Direct financial loss and abuse of the ordering system.

---

## 6. Root Cause

The application trusts client-side data for a value that should be controlled by the server.

---

## 7. Remediation

1. Never trust prices or other business-critical values from the client.
2. Look up product data on the server from the database.
3. Validate all order data server-side before processing.
4. Log and monitor unusual order values.

---

## 8. Tools Used

- Burp Suite Community Edition
- Burp Repeater
- Web Browser
- PortSwigger Web Security Academy

---

## 9. Key Takeaways

- Business logic flaws often do not look like classic vulnerabilities.
- Any value that affects money or permissions must be validated server-side.
- Client-side controls are for usability, not security.
- Reviewing requests for hidden or editable parameters is a key testing step.

---

## 10. References

- [PortSwigger: Business Logic Vulnerabilities](https://portswigger.net/web-security/logic-flaws)
- [OWASP: Business Logic Security](https://owasp.org/www-community/vulnerabilities/Business_logic_vulnerability)
