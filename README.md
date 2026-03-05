# Hardware Intelligence Jarvis

A Jarvis-style AI assistant for makers, engineers, and hardware builders.

## Overview

This system reads datasheets, writes firmware, debugs circuits, controls lab instruments, and manages the full lifecycle of a physical build. It maps directly onto the hardware workflow:

- **Vision** reads schematics and oscilloscope screenshots
- **Research Agent** digs into datasheets and application notes
- **Coding Agent** writes firmware
- **Execution Agent** flashes and runs it
- **Critic Agent** reads the output and diagnoses what went wrong
- **Memory layer** holds every datasheet, every project file, every component in your current BOM

## Architecture


Voice/Chat Input → Planner LLM → Agent Controller → specialized agents
    ↓
[Component Library RAG + Project History]


### Specialized Agents

1. **Datasheet Agent** - Fetches datasheets, extracts sections using vision
2. **Schematic Agent** - Reads schematics, identifies circuit topology
3. **Firmware Agent** - Writes embedded C/MicroPython/Arduino code
4. **Debug Agent** - Analyzes serial output and scope screenshots
5. **Component Agent** - Manages component library and BOM generation
6. **Instrument Agent** - Controls lab instruments via VISA protocol

### Tools

- PDF vision (schematic + scope screenshots)
- Browser tool (datasheet fetch, DigiKey, LCSC, forum search)
- Code execution (compile + flash via OpenOCD/avrdude/esptool)
- Serial tool (UART monitor, command injection)
- Instrument tool (VISA protocol — Rigol, Keysight, Siglent APIs)
- Filesystem tool (KiCad files, hex files, project structure)

## Features

- Local-first, runs on engineer's workstation
- Connects to real hardware via USB/serial/JTAG
- Semantic search through component library
- Automated firmware generation and flashing
- Real-time debugging with scope screenshots
- Instrument control and automated test sequences

## Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Run the server: `python src/main.py`
3. Access via browser at `http://localhost:8000`

## System Requirements

- Python 3.9+
- Docker (for full deployment)
- USB/serial hardware interfaces
- Connected lab instruments (optional)

## License

MIT