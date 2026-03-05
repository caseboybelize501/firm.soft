import requests
import json

class LlamaService:
    def __init__(self, base_url: str = "http://llama:8000"):
        self.base_url = base_url

    def generate(self, prompt: str, max_tokens: int = 512) -> str:
        # Generate text using LLaMA
        try:
            response = requests.post(
                f"{self.base_url}/generate",
                json={
                    "prompt": prompt,
                    "max_tokens": max_tokens
                }
            )
            
            if response.status_code == 200:
                return response.json()["text"]
            else:
                return f"Error: {response.status_code}"
        except Exception as e:
            print(f"LLaMA generation error: {e}")
            return "Error generating text"

    def plan_task(self, request: str, context: dict) -> dict:
        # Plan hardware task using LLaMA
        prompt = f"You are an experienced embedded systems engineer. The developer has said: {request}\nActive project: {context['project']}\nMCU: {context['mcu']}\nComponents: {context['components']}\nIdentify: what is being attempted, what agent handles it, what information is needed first.\nReturn JSON: {{\"task_type\", \"primary_agent\", \"supporting_agents\": [], \"information_needed_first\": [], \"likely_gotchas\": [], \"suggested_first_step\": \"\"}}"
        
        response = self.generate(prompt, 512)
        try:
            return json.loads(response)
        except Exception as e:
            print(f"JSON parsing error: {e}")
            return {}

    def generate_firmware(self, task: str, mcu: str, components: list, language: str = "C") -> str:
        # Generate firmware code using LLaMA
        prompt = f"Write {language} firmware for {mcu} to interface with {components[0]}.\nInterface: SPI.\nTask: {task}.\nRequirements: compile-ready, commented at every non-obvious line, initialization sequence matches datasheet exactly, error handling for timeout and NACK. Include: pin configuration, peripheral init, main task function, and a test sequence that prints readable output to UART."
        
        return self.generate(prompt, 4096)

    def analyze_debug(self, symptom: str, serial_log: str = None, scope_output: str = None,
                      datasheet_timing: str = None, code_section: str = None) -> str:
        # Analyze debug situation using LLaMA
        prompt = f"Analyze this hardware debug situation.\nSymptom: {symptom}.\nExpected behavior: [EXPECTED].\nSerial output: {serial_log}.\nScope screenshot description: {scope_output}.\nComponent timing specs: {datasheet_timing}.\nFirmware relevant section: {code_section}.\nDiagnose. Be specific — name the signal, the timing violation, the register value, or the hardware condition that is causing this."
        
        return self.generate(prompt, 1024)