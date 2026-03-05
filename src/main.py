import asyncio
import uvicorn
from fastapi import FastAPI, WebSocket
from src.planner.hardware_planner import HardwarePlanner
from src.tools.serial_tool import SerialTool
from src.tools.instrument_tool import InstrumentTool

db = None
planner = HardwarePlanner()
serial_tool = SerialTool()
instrument_tool = InstrumentTool()

app = FastAPI(title="Hardware Intelligence Jarvis")

@app.websocket("/ws/hardware")
async def hardware_session(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        response = planner.plan(data)
        await websocket.send_text(response)

@app.get("/health")
def health_check():
    return {
        "instruments_connected": instrument_tool.is_connected(),
        "components_indexed": True,
        "hardware_connected": True,
        "agents_ready": True
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)