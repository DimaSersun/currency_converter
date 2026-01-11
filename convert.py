import sys
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENEXCHANGE_APP_ID")

if not API_KEY:
    print("API key not found. Please set OPENEXCHANGE_APP_ID in .env file.")
    sys.exit(1)


def main():
    if len(sys.argv) != 4:
        print("Usage: python convert.py <amount> <FROM> <TO>")
        sys.exit(1)

    try:
        amount = float(sys.argv[1])
    except ValueError:
        print("Amount must be a number")
        sys.exit(1)

    from_currency = sys.argv[2].upper()
    to_currency = sys.argv[3].upper()

    url = "https://openexchangerates.org/api/latest.json"
    params = {"app_id": API_KEY}

    try:
        response = requests.get(url,timeout=5, params=params)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        print("Network error: unable to fetch exchange rates")
        sys.exit(1)

    rates = data.get("rates")

    if from_currency not in rates or to_currency not in rates:
        print(f"Invalid currency code: {from_currency} or {to_currency}")
        sys.exit(1)

    rate_from = rates[from_currency]
    rate_to = rates[to_currency]

    usd_amount = amount / rate_from
    result = usd_amount * rate_to
    rate = rate_to / rate_from

    print(f"{amount:.2f} {from_currency} = {result:.2f} {to_currency}")
    print(f"(rate: 1 {from_currency} = {rate:.6f} {to_currency})")


if __name__ == "__main__":
    main()
