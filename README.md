# Currency Converter

This CLI tool converts currency from one unit to another using real-time exchange rates from exchangerate-api.

## Features
- Converts any amount between currencies
- Uses live exchange rates
- Supports 160+ currencies

## How to Run

1. Run the setup script:
    ```
    setup_env.bat
    ```

2. Activate the virtual environment:
    ```
    venv\Scripts\activate
    ```

3. Run the script:
    ```
    python main.py
    ```

## Example
```
Convert from (e.g. USD): USD
Convert to (e.g. INR): INR
Enter amount in USD: 100

Fetching real-time exchange rates...

100 USD = 8345.50 INR
```