# IP Geolocation and Logging

## Description
This project reads IP addresses from `ips.txt`, retrieves their geographical information using the ipinfo.io API, and stores the IP address and city in a CSV file.

## Technologies Used
- Python
- Requests
- CSV
- Logging
- ipinfo.io API

## How to Run

1. Install the required package:

   `pip install requests`

2. Run the program:

   `python iplookup/ip_lookup.py`

## Input
The program reads IP addresses from `ips.txt`.

## Output
- `ip_locations.csv` – Stores IP addresses and their corresponding cities.
- `ip_lookup.log` – Stores timestamps, IP addresses, HTTP status codes, and resolved cities or error messages.

## Error Handling
The program handles request timeouts, HTTP errors, missing city information, and invalid JSON responses. Missing city information is stored as `Unknown`.

## Author
Python Engineering Intern Assignment