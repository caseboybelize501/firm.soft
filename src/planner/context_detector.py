import re
from src.models import ProjectContext

class ContextDetector:
    def __init__(self):
        self.mcu_patterns = [
            r"(STM32F\d+|ESP32|Arduino Nano|Teensy)"
        ]
        self.protocol_patterns = [
            r"(SPI|I2C|UART|GPIO)"
        ]

    def detect_mcu(self, text: str) -> str:
        for pattern in self.mcu_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group()
        return "unknown"

    def detect_protocol(self, text: str) -> str:
        for pattern in self.protocol_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group()
        return "unknown"

    def extract_context(self, request: str) -> ProjectContext:
        return ProjectContext(
            mcu=self.detect_mcu(request),
            components=[],
            protocol=self.detect_protocol(request)
        )