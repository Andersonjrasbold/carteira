# providers/base.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any

class QuotesProvider(ABC):
    @abstractmethod
    def last_quote(self, ticker: str) -> Dict[str, Any]: ...

class OptionsProvider(ABC):
    @abstractmethod
    def option_chain(self, underlying: str, expiration=None) -> List[Dict[str, Any]]: ...

class DividendsProvider(ABC):
    @abstractmethod
    def dividends(self, ticker: str) -> List[Dict[str, Any]]: ...
