# SQL Injection in WHERE Clause — Retrieving Hidden Data

## Training Environment

- **Platform:** PortSwigger Web Security Academy
- **Lab:** SQL injection vulnerability in WHERE clause allowing retrieval of hidden data
- **Difficulty:** Apprentice
- **Category:** SQL Injection
- **Vulnerability:** SQL Injection
- **Status:** Solved

**Lab URL:** https://portswigger.net/web-security/sql-injection/lab-retrieve-hidden-data

**CVSS 3.1:** `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` — **7.5 High**

**Evidence:** [request](../evidence/lab-08-request.png)

> This report documents testing in an intentionally vulnerable training environment. It is not a real-world bug bounty finding.

---

## 1. Summary

The product category filter is vulnerable to SQL injection.

The `category` parameter is inserted into a SQL query without proper sanitization, allowing the query logic to be modified.

Supplying `' OR 1=1--` in the `category` parameter causes the query to return all products, including unreleased ones.

---

## 2. Steps to Reproduce

### Step 1: Locate the Filter

Browse to a product category, for example:

    GET /filter?category=Gifts HTTP/2

### Step 2: Test the Parameter

Send the request to Burp Repeater and inject a quote to observe the response.

### Step 3: Inject the Payload

Replace the category value with:

    GET /filter?category=Gifts' OR 1=1-- HTTP/2

### Step 4: Verify the Result

The response contains all products, including unreleased items that are normally hidden.

The lab displays the solved confirmation.

---

## 3. Expected Behavior

The `category` parameter should be treated as data, not as part of the SQL query.

Only products in the requested category should be returned.

---

## 4. Observed Behavior

The injected condition `OR 1=1` makes the WHERE clause always true.

The query returns every product in the database, including hidden ones.

---

## 5. Security Impact

### Confirmed Impact

An attacker can retrieve hidden data (unreleased products) by modifying the SQL query logic.

### Potential Impact

SQL injection can lead to disclosure of other database contents, authentication bypass, or in some cases data modification and remote code execution.

---

## 6. Root Cause

User-controlled input is concatenated into a SQL query without parameterization.

---

## 7. Remediation

1. Use parameterized queries (prepared statements) for all database access.
2. Avoid concatenating user input into SQL strings.
3. Apply least privilege to the database account.
4. Validate input where appropriate.

---

## 8. Tools Used

- Burp Suite Community Edition
- Burp Repeater
- Web Browser
- PortSwigger Web Security Academy

---

## 9. Key Takeaways

- A single quote can reveal whether input reaches a SQL query.
- `OR 1=1` is a simple way to test whether a WHERE clause can be manipulated.
- Parameterized queries are the primary defense against SQL injection.
- Hidden data is still data: access control cannot rely on the UI hiding it.

---

## 10. References

- [PortSwigger: SQL Injection](https://portswigger.net/web-security/sql-injection)
- [OWASP: SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
