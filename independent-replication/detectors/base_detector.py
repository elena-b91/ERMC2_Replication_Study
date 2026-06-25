from abc import ABC, abstractmethod

class BaseDetector(ABC):

    @abstractmethod
    def detect(self, file_path: str, code: str):
        pass