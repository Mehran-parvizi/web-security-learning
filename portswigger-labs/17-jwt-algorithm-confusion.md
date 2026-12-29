# JWT Authentication Bypass via Algorithm Confusion (No Exposed Key)

## Training Environment

- **Platform:** PortSwigger Web Security Academy
- **Lab:** JWT authentication bypass via algorithm confusion with no exposed key
- **Difficulty:** Expert
- **Category:** JWT Attacks
- **Vulnerability:** Algorithm Confusion
- **Status:** Solved

**Lab URL:** https://portswigger.net/web-security/jwt/algorithm-confusion/lab-jwt-authentication-bypass-via-algorithm-confusion-with-no-exposed-key

**CVSS 3.1:** `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N` — **9.1 Critical**

**Evidence:** [request](../evidence/lab-17-request.png)

> This report documents testing in an intentionally vulnerable training environment. It is not a real-world bug bounty finding.

---

## 1. Summary

The application verifies JWTs using an RSA public key but does not restrict the `alg` header.

This allows an algorithm confusion attack: the public key can be used as an HMAC secret to sign a token with `alg: HS256`.

The public key is not exposed directly, but it can be derived from two JWTs signed by the server.

---

## 2. Steps to Reproduce

### Step 1: Obtain Two JWTs

Log in as the test user and capture the session JWT. Log in again to obtain a second JWT signed by the same key.

### Step 2: Derive the Public Key

Use the sig2n tool to derive candidate public keys from the two tokens:

    docker run --rm -it portswigger/sig2n <JWT1> <JWT2>

The tool outputs candidate public keys. Test each candidate by using it as an HMAC secret.

### Step 3: Forge a Token

In Burp JWT Editor, create a symmetric key from the working public key.

Change the token header to `alg: HS256`, set the payload `sub` to `administrator`, and sign the token with the symmetric key.

### Step 4: Access the Admin Panel

Send a request to `/admin` with the forged token in the session cookie.

The admin panel is accessible. Delete the user `carlos` to solve the lab.

---

## 3. Expected Behavior

The server should enforce the expected algorithm and verify the signature with the correct key type.

---

## 4. Observed Behavior

The server accepts `HS256` tokens signed with the RSA public key, because it uses the public key as an HMAC secret when `alg` is `HS256`.

---

## 5. Security Impact

### Confirmed Impact

An attacker can forge a valid token for any user, including the administrator.

### Potential Impact

Full account takeover and administrative access.

---

## 6. Root Cause

The application trusts the `alg` header from the token and does not restrict it to the expected algorithm.

---

## 7. Remediation

1. Enforce the expected algorithm server-side; never trust the `alg` header.
2. Use a JWT library that validates the algorithm against an allowlist.
3. Do not use the public key as an HMAC secret.
4. Rotate keys and monitor for anomalous tokens.

---

## 8. Tools Used

- Burp Suite Community Edition
- Burp JWT Editor
- sig2n
- PortSwigger Web Security Academy

---

## 9. Key Takeaways

- Algorithm confusion happens when the server accepts an attacker-chosen `alg`.
- An RSA public key can be abused as an HMAC secret.
- Public keys can sometimes be derived from signed tokens.
- Always pin the expected algorithm.

---

## 10. References

- [PortSwigger: JWT Attacks](https://portswigger.net/web-security/jwt)
- [PortSwigger: Algorithm Confusion](https://portswigger.net/web-security/jwt/algorithm-confusion)
