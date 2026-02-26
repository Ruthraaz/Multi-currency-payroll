import json

def convert_to_euro(employee_dict):
    rates = {
        "BRL": 6.0,
        "USD": 1.1,
        "GBP": 0.85
    }
    currency = employee_dict["currency"]

    if currency in rates:
        employee_dict["salary_eur"] = round(employee_dict["salary"] / rates[currency], 2)
    else:
        employee_dict["salary_eur"] = 0
        print(f"Warning: Currency '{currency}' not recognized for employee {employee_dict['name']}.")
    return employee_dict

company_payroll = [
    {"name": "Alice", "salary": 6000, "currency": "BRL"},
    {"name": "Bob", "salary": 5000, "currency": "USD"},
    {"name": "Dave", "salary": 4000, "currency": "GBP"}
]
final_report = []

for employee in company_payroll:
    convert_to_euro(employee)

    if employee["salary_eur"] >= 2000:
        employee["status"] = "Senior Pay"
    else:
        employee["status"] = "Standard Pay"
    
    final_report.append(employee)

print("\n--- Final Report for HQ ---")
print(json.dumps(final_report, indent=4))
