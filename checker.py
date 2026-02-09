import re
##access the file
file_path = "config.txt"
##read the file
with open(file_path, "r") as file:
    content = file.read()
##rules
compliance_checks = {
    "GDPR Article 32 - Encryption": r"(encrypt|encryption|aes|rsa)",
    "HIPAA 164.312 - Audit Logs": r"(log_retention|audit_log|logging)",
    "GDPR Article 5 - Data Retention": r"(retention|retain)"
}

print("=== SECURITY COMPLIANCE REPORT ===\n")

for rule, pattern in compliance_checks.items():
    if re.search(pattern, content, re.IGNORECASE):
        print(f"[PASS] {rule}")
    else:
        print(f"[FAIL] {rule}")
