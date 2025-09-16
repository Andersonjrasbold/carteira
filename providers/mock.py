# providers/mock.py
from .base import QuotesProvider, OptionsProvider, DividendsProvider
from datetime import date, timedelta

class MockQuotes(QuotesProvider):
    def last_quote(self, ticker): return {"ticker": ticker, "last": 10.12}

class MockOptions(OptionsProvider):
    def option_chain(self, underlying, expiration=None):
        return [
            {"ticker":"PETRI28","right":"CALL","strike":30.0,"exp":"2025-10-21","last":0.55},
            {"ticker":"PETRP28","right":"PUT","strike":24.0,"exp":"2025-10-21","last":0.42},
        ]

class MockDividends(DividendsProvider):
    def dividends(self, ticker):
        ex = date.today() + timedelta(days=15)
        com = ex - timedelta(days=1)
        pay = ex + timedelta(days=30)
        return [{"ticker":ticker,"type":"DIVIDEND","amount":0.75,"date_com":str(com),"date_ex":str(ex),"pay_date":str(pay)}]
