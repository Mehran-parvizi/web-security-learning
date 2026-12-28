# Tools

Small scripts used during lab testing.

## timing_enum.py

Measures login response times for a list of usernames and reports median and standard deviation, to detect timing-based username enumeration.

Usage:

Use only on targets you are authorized to test.

```bash
pip install requests
python3 timing_enum.py "https://TARGET/login" "wiener,not_a_real_user"
