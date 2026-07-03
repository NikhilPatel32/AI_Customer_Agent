from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.ai.graph.workflow import run_agent

router = APIRouter(tags=["WebSocket"])


@router.websocket("/ws/{call_id}")
async def websocket_endpoint(websocket: WebSocket, call_id: int):
    """
    One websocket connection per call. Each text frame sent by the
    client is treated as a customer utterance; the agent's structured
    result (response, intent, sentiment, escalation flag) is sent back
    as JSON.
    """

    await websocket.accept()

    try:
        while True:
            data = await websocket.receive_text()

            result = await run_agent(
                user_message=data,
                call_id=call_id,
            )

            await websocket.send_json(result)

    except WebSocketDisconnect:
        print(f"Client disconnected from call {call_id}")
