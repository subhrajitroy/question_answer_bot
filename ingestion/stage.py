from abc import ABC, abstractmethod
from typing import Any

class Stage(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def start(self, request:Any) -> Any:
        pass