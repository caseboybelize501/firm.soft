import serial
import asyncio
from typing import AsyncGenerator

class SerialTool:
    def __init__(self):
        self.connection = None

    def connect(self, port: str, baudrate: int = 115200) -> bool:
        try:
            self.connection = serial.Serial(port, baudrate)
            return True
        except Exception as e:
            print(f"Serial connection error: {e}")
            return False

    def read(self, timeout: float = 1.0) -> str:
        if not self.connection:
            return ""
        
        try:
            data = self.connection.read_all()
            return data.decode('utf-8')
        except Exception as e:
            print(f"Serial read error: {e}")
            return ""

    def write(self, command: str) -> bool:
        if not self.connection:
            return False
        
        try:
            self.connection.write(command.encode())
            return True
        except Exception as e:
            print(f"Serial write error: {e}")
            return False

    def monitor(self, port: str) -> AsyncGenerator[str, None]:
        # Stream serial output
        while True:
            data = self.read()
            if data:
                yield data
            await asyncio.sleep(0.1)