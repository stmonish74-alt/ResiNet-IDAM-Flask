
import requests
import csv

url = "http://127.0.0.1:5000/api/zero-trust/logs"

response = requests.get(url)

print("HTTP Status:", response.status_code)

if response.status_code == 200:
    result = response.json()
    logs = result.get("logs", [])

    print("Total Audit Logs:", result.get("total_logs"))

    for log in logs:
        print(
            log["username"],
            "|",
            log["decision"],
            "|",
            log["reason"]
        )

    if logs:
        with open(
            "zero_trust_audit_report.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=logs[0].keys()
            )
            writer.writeheader()
            writer.writerows(logs)

        print("CSV audit report exported successfully.")
    else:
        print("No audit records found.")
else:
    print(response.text)
