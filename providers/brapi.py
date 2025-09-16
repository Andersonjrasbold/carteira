# providers/brapi.py
import requests, os
from .base import QuotesProvider, DividendsProvider

BRAPI = os.getenv("BRAPI_BASE", "https://brapi.dev/api")

class BrapiQuotes(QuotesProvider):
    def last_quote(self, ticker):
        r = requests.get(f"{BRAPI}/quote/{ticker}")
        r.raise_for_status()
        data = r.json().get("results", [])[0]
        return {"ticker": ticker, "last": data.get("regularMarketPrice")}

class BrapiDividends(DividendsProvider):
    def dividends(self, ticker):
        r = requests.get(f"{BRAPI}/dividends/{ticker}")
        r.raise_for_status()
        items = r.json().get("dividends", [])
        out = []
        for d in items:
            out.append({
                "ticker": ticker,
                "type": d.get("type","DIVIDEND"),
                "amount": d.get("amount"),
                "date_com": d.get("dateWith"),
                "date_ex": d.get("dateEx"),
                "pay_date": d.get("paymentDate"),
            })
        return out
