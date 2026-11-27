import matplotlib.pyplot as plt
from pathlib import Path
data = {
    "Rev101": 2500,
    "Rev102": 3500,
    "Exp101": 1000,
    "Rev103": 4500,
    "Exp102": 1500
}

revTypes = {
    "Rev101": "Product Sales",
    "Rev102": "Service Revenue",
    "Rev103": "Subscription Revenue"
}
for key in data:
    if key.startswith("Rev"):
        print(key, data[key])
def get_rev_name(revId):
    if revId in revTypes:
        return revTypes[revId]
    else:
        return "Unknown"
for key in data:
    if key.startswith("Rev"):
        revenue_name = get_rev_name(key)
        revenue_value = data[key]

        print(revenue_name, revenue_value)
revenue_names = []
revenue_values = []

for key in data:
    if key.startswith("Rev"):
        revenue_name = get_rev_name(key)
        revenue_value = data[key]

        revenue_names.append(revenue_name)
        revenue_values.append(revenue_value)

print("Revenue Names:", revenue_names)
print("Revenue Values:", revenue_values)
total_revenue = sum(revenue_values)

print("Total Revenue:", total_revenue)

plt.figure(figsize=(8, 5))

plt.bar(revenue_names, revenue_values)

plt.xlabel("Revenue Type")
plt.ylabel("Revenue Amount")
plt.title("Revenue Analysis")

plt.xticks(rotation=15)

for i, value in enumerate(revenue_values):
    plt.text(i, value, f"{value:.3f}", ha="center", va="bottom")

plt.tight_layout()

plt.savefig("revenue_plot.png")

plt.show()