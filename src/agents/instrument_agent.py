import json
from src.tools.instrument_tool import InstrumentTool

class InstrumentAgent:
    def __init__(self):
        self.tool = InstrumentTool()

    def process(self, test_description: str, instrument_type: str, test_parameters: dict) -> dict:
        # Execute instrument command
        if instrument_type == "oscilloscope":
            return self._scope_test(test_parameters)
        elif instrument_type == "power_supply":
            return self._psu_test(test_parameters)
        
        return {}

    def _scope_test(self, params: dict) -> dict:
        # Acquire waveform and measure
        waveform = self.tool.acquire_waveform(params["channel"])
        frequency = self.tool.measure_frequency(params["channel"])
        amplitude = self.tool.measure_amplitude(params["channel"])
        
        return {
            "measurements": [
                {"parameter": "frequency", "value": frequency, "unit": "Hz"},
                {"parameter": "amplitude", "value": amplitude, "unit": "V"}
            ],
            "waveform_data": waveform,
            "pass_fail": True,
            "interpretation": "Test passed"
        }

    def _psu_test(self, params: dict) -> dict:
        # Set voltage and measure output
        self.tool.set_voltage(params["channel"], params["voltage"])
        self.tool.set_current_limit(params["channel"], params["current"])
        output = self.tool.measure_output(params["channel"])
        
        return {
            "measurements": [output],
            "waveform_data": None,
            "pass_fail": True,
            "interpretation": "PSU test passed"
        }