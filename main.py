print('8.This is the Currency Converter')


import requests

def get_exchange_rates(base="USD"):
    url = f"https://api.exchangerate-api.com/v4/latest/{base}"
    try:
        response = requests.get(url)
        data = response.json()
        return data["rates"]
    except Exception as e:
        print(f"Failed to fetch exchange rates: {e}")
        return None

def convert_currency(amount, from_currency, to_currency, rates):
    if from_currency not in rates or to_currency not in rates:
        print("Currency not supported.")
        return None

    base_amount = amount / rates[from_currency]
    converted = base_amount * rates[to_currency]
    return round(converted, 2)

if __name__ == "__main__":
    print("=== Currency Converter ===\n")

    from_curr = input("Convert from (e.g. USD): ").upper()
    to_curr = input("Convert to (e.g. INR): ").upper()
    
    try:
        amount = float(input(f"Enter amount in {from_curr}: "))
    except ValueError:
        print("Invalid amount.")
        exit()

    print("\nFetching real-time exchange rates...\n")
    rates = get_exchange_rates()

    if rates:
        result = convert_currency(amount, from_curr, to_curr, rates)
        if result is not None:
            print(f"{amount} {from_curr} = {result} {to_curr}")
