import subprocess
import os

class CompilerTool:
    def __init__(self):
        self.compiler_path = "arm-none-eabi-gcc"
        self.openocd_path = "openocd"

    def compile(self, source_files: list, output_file: str, mcu_family: str) -> bool:
        # Compile firmware
        try:
            cmd = [self.compiler_path, "-mcpu=cortex-m4", "-mthumb"]
            cmd.extend(source_files)
            cmd.extend(["-o", output_file])
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            return result.returncode == 0
        except Exception as e:
            print(f"Compilation error: {e}")
            return False

    def flash(self, firmware_file: str, target: str) -> bool:
        # Flash firmware to hardware
        try:
            cmd = [self.openocd_path, "-f", f"interface/{target}.cfg"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            return result.returncode == 0
        except Exception as e:
            print(f"Flashing error: {e}")
            return False