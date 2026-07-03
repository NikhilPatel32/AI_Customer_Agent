from fastapi import APIRouter

from app.api.routes.health import router as health_router
from app.api.routes.websocket import router as ws_router
from app.api.routes.order import router as order_router
from app.api.routes.calls import router as calls_router
from app.core.constants import API_PREFIX

api_router = APIRouter()

# Health check stays unprefixed (conventional for load balancer probes)
api_router.include_router(health_router)

# WebSocket stays unprefixed too (/ws/{call_id})
api_router.include_router(ws_router)

# REST business routes live under /api/v1
v1_router = APIRouter(prefix=API_PREFIX)
v1_router.include_router(order_router)
v1_router.include_router(calls_router)

# Twilio routes exist at app/api/routes/twilio.py but are intentionally
# NOT registered here. Nothing in this app will call out to Twilio's
# API or accept Twilio webhooks unless you re-add the line below.
# v1_router.include_router(twilio_router)

api_router.include_router(v1_router)
