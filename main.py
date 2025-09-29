import requests
import json
from datetime import datetime

class CryptoAgent:
    def __init__(self, base_url="https://api.coingecko.com/api/v3"):
        self.base_url = base_url

    def get_price(self, coin="bitcoin", currency="usd"):
        """Fetch current price of a cryptocurrency"""
        url = f"{self.base_url}/simple/price"
        params = {"ids": coin, "vs_currencies": currency}
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            return data.get(coin, {}).get(currency, "Not Found")
        return f"Error: {response.status_code}"

    def get_market_data(self, coin="bitcoin"):
        """Fetch detailed market data"""
        url = f"{self.base_url}/coins/{coin}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return {
                "Name": data["name"],
                "Symbol": data["symbol"].upper(),
                "Current Price (USD)": data["market_data"]["current_price"]["usd"],
                "Market Cap (USD)": data["market_data"]["market_cap"]["usd"],
                "24h Change (%)": data["market_data"]["price_change_percentage_24h"]
            }
        return {"error": f"Status {response.status_code}"}

    def greet(self):
        return f"🤖 Hello! I am your Crypto Agent.\n📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"


def main():
    agent = CryptoAgent()
    print(agent.greet())

    print("\n=== Bitcoin Price ===")
    print("BTC (USD):", agent.get_price("bitcoin", "usd"))

    print("\n=== Ethereum Market Data ===")
    eth_data = agent.get_market_data("ethereum")
    print(json.dumps(eth_data, indent=2))


if __name__ == "__main__":
    main()
