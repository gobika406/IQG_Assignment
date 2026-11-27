import requests
import csv
import logging
from pathlib import Path
folder_path = Path(__file__).resolve().parent
logging.basicConfig(
    filename=folder_path / "ip_lookup.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    encoding="utf-8",
    force=True
)
file_path = folder_path / "ips.txt"

with open(file_path, "r") as file:
    ip_addresses = [line.strip() for line in file if line.strip()]
results = []
for ip in ip_addresses:
    url = f"https://ipinfo.io/{ip}/geo"
    city = "Unknown"
    status_code = "N/A"

    try:
        response = requests.get(url, timeout=10)
        status_code = response.status_code

        if status_code == 200:
            data = response.json()
            city = data.get("city", "Unknown")

            if not city:
                city = "Unknown"
                logging.info(
                    "IP: %s | Status: %s | Error: City not found",
                    ip, status_code
                )
            else:
                logging.info(
                    "IP: %s | Status: %s | City: %s",
                    ip, status_code, city
                )

        else:
            logging.error(
                "IP: %s | Status: %s | Error: HTTP request failed",
                ip, status_code
            )

    except requests.exceptions.Timeout:
        logging.error("IP: %s | Status: %s | Error: Request timed out", ip, status_code)

    except requests.exceptions.RequestException as error:
        status_code = (
            error.response.status_code
            if error.response is not None else "N/A"
        )
        logging.error(
            "IP: %s | Status: %s | Error: %s",
            ip, status_code, error
        )

    except ValueError:
        logging.error(
            "IP: %s | Status: %s | Error: Invalid JSON response",
            ip, status_code
        )

    results.append([ip, city])
csv_path = folder_path / "ip_locations.csv"

with open(csv_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["ip", "city"])
    writer.writerows(results)

print("IP lookup completed!")
print("CSV file created:", csv_path)
print("Log file created:", folder_path / "ip_lookup.log")
