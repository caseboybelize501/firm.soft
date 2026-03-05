import json
from src.models import ProjectContext
from src.tools.browser_tool import BrowserTool

class HardwarePlanner:
    def __init__(self):
        self.browser = BrowserTool()

    def plan(self, request: str) -> str:
        # Simulate LLM response
        return json.dumps({
            "task_type": "firmware_generation",
            "primary_agent": "FirmwareAgent",
            "supporting_agents": ["DatasheetAgent", "ComponentAgent"],
            "information_needed_first": ["MCU type", "component specifications"],
            "likely_gotchas": ["timing violations", "incorrect pin mapping"],
            "suggested_first_step": "Fetch datasheet for component"
        })

    def detect_context(self, request: str) -> ProjectContext:
        # Detect MCU, components, protocol from natural language
        return ProjectContext(mcu="STM32F407", components=["SPI sensor"], protocol="SPI")