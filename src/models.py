from pydantic import BaseModel
from typing import List, Optional

class ProjectContext(BaseModel):
    mcu: str
    components: List[str]
    protocol: str

    class Config:
        schema_extra = {
            "example": {
                "mcu": "STM32F407",
                "components": ["SPI sensor"],
                "protocol": "SPI"
            }
        }

class Component(BaseModel):
    part_number: str
    manufacturer: str
    category: str
    package: str
    quantity_on_hand: int
    location_in_lab: str
    datasheet_url: str
    last_used_project: Optional[str]

    class Config:
        schema_extra = {
            "example": {
                "part_number": "LM358N",
                "manufacturer": "TI",
                "category": "Op-Amp",
                "package": "SOIC-8",
                "quantity_on_hand": 10,
                "location_in_lab": "Shelf A",
                "datasheet_url": "https://www.ti.com/lit/ds/symlink/lm358.pdf"
            }
        }

class FirmwareVersion(BaseModel):
    project_id: int
    file_path: str
    version: str
    created_at: str

    class Config:
        schema_extra = {
            "example": {
                "project_id": 1,
                "file_path": "firmware.hex",
                "version": "v1.0.0",
                "created_at": "2024-01-01T00:00:00Z"
            }
        }

class TestRun(BaseModel):
    project_id: int
    test_name: str
    passed: bool
    created_at: str

    class Config:
        schema_extra = {
            "example": {
                "project_id": 1,
                "test_name": "SPI communication",
                "passed": True,
                "created_at": "2024-01-01T00:00:00Z"
            }
        }

class DebugSession(BaseModel):
    project_id: int
    symptom: str
    serial_output: Optional[str]
    scope_screenshot: Optional[str]
    firmware_file: Optional[str]
    component_context: List[str]
    diagnosis: str
    root_cause: str
    fix: str
    confidence: float

    class Config:
        schema_extra = {
            "example": {
                "project_id": 1,
                "symptom": "Sensor not responding",
                "serial_output": "Timeout error",
                "scope_screenshot": "screenshot.png",
                "firmware_file": "main.hex",
                "component_context": ["SPI sensor"],
                "diagnosis": "Incorrect pin mapping",
                "root_cause": "MISO pin not connected",
                "fix": "Connect MISO to correct pin",
                "confidence": 0.9
            }
        }