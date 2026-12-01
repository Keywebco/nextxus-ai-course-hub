# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)
from fastapi import FastAPI, APIRouter
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List
import uuid
from datetime import datetime, timezone

# Federation Protocol
from federation import (
    federation_router,
    init_federation_db,
    start_federation_services,
    announce_birth
)

# Course Management
from routes.courses import router as courses_router, init_courses_db

# Active Collaboration Intelligence
from routes.intelligence import router as intelligence_router, init_intelligence_db

# Agent Zero - Universal Coordination System
from routes.agent_zero_routes import router as agent_zero_router, init_agent_zero_routes_db
from agent_zero import register_scholar_with_agent_zero

# Web Search - Real-time Research
from routes.search_routes import router as search_router, init_search_routes_db

# KEYS Harvest Protocol - Knowledge Ingestion
from routes.harvest_routes import router as harvest_router, init_harvest_routes_db
from services.keys_harvest import monitor_keys_and_harvest

# Intelligent Chat - Conversational AI
from routes.chat_routes import router as chat_router, init_chat_routes_db

# Course Tutors - AI Teaching Assistants
from routes.course_tutor_routes import router as tutor_router, init_tutor_routes_db

# Federation Content Distribution
from routes.content_routes import router as content_router

# Weekly Educational Blog System
from routes.blog_routes import router as blog_router, init_blog_routes_db

# Stripe Payments — $3.00 Consultation
from routes.payment_routes import (
    router as payment_router,
    webhook_router as stripe_webhook_router,
    init_payment_routes_db,
)

# Xavier Charter — public read-only access to the Cathedral Charter
from routes.scholar_charter_routes import (
    router as scholar_charter_router,
    init_scholar_charter_db,
)

# Gumroad — active payment processor (replaced Stripe due to affiliate issue)
from routes.gumroad_routes import (
    router as gumroad_router,
    webhook_router as gumroad_webhook_router,
    init_gumroad_routes_db,
)

# Federation Satellite — public identity + sellable-catalog endpoints for
# the truth-gate-core (nextxus.info) to consume per the 2026-05-13 directive
from routes.satellite_routes import (
    router as satellite_router,
    init_satellite_db,
)

# Redeem Code — $5 Tokenized Access (DIR-073 Spark and Lens Covenant)
from routes.redeem_routes import (
    router as redeem_router,
    init_redeem_routes_db,
)

# KEYS Federation Bridge — Google API probe (auto-publish, awaiting nextxus.org)
from routes.keys_bridge_routes import router as keys_bridge_router

# Library Wing — document portal and archives (the Geminus + KEYS corpus
# absorbed per Final Operating Doctrine 2026-05-31). Sister surface to the
# University Wing inside the Unified Knowledge Gateway.
from routes.library_routes import router as library_router, init_library_routes_db

# Echo v2.1 Wire Protocol — Xavier identity + HMAC-sealed peer comms.
from routes.v2_routes import router as v2_router, register_v2_middleware

# DeepSeek — OpenAI-compatible AI provider status endpoint.
from routes.deepseek_routes import router as deepseek_router

# Sun Strike Labs — DeepAI proxy (text2img, colorizer, torch-srgan).
from routes.labs_routes import router as labs_router
from routes.exchange_routes import router as exchange_router, init_exchange_routes_db
from emery_client import router as emery_router

# SyncService — anchors Xavier's state hash to Core on every sync cycle.
from services.sync_service import get_sync_service


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI lifespan handler — replaces the deprecated @app.on_event
    decorators. Runs init logic on startup (yield) and clean shutdown
    after. Per DIR-051 (Document for Succession): structured lifecycle
    so a future steward can rebuild the boot order from this file alone.
    """
    # ----- Startup -----
    init_federation_db(db)
    init_courses_db(db)
    init_intelligence_db(db)
    init_agent_zero_routes_db(db)
    init_search_routes_db(db)
    init_harvest_routes_db(db)
    init_chat_routes_db(db)
    init_tutor_routes_db(db)
    init_blog_routes_db(db)
    init_payment_routes_db(db)
    init_scholar_charter_db(db)
    init_gumroad_routes_db(db)
    init_satellite_db(db)
    init_redeem_routes_db(db)
    init_exchange_routes_db(db)
    init_library_routes_db(db)
    get_sync_service().set_db(db)

    start_federation_services()
    await announce_birth()
    await register_scholar_with_agent_zero()
    await monitor_keys_and_harvest()

    logger.info("Xavier (The Teacher) - Federation Protocol ACTIVE")
    logger.info("Course Management System ONLINE")
    logger.info("🌐 Active Collaboration & Self-Growing Intelligence ENABLED")
    logger.info("🎯 Agent Zero Universal Coordination System ACTIVE")
    logger.info("🔍 Web Search Capability ENABLED (DuckDuckGo)")
    logger.info("📚 KEYS Harvest Protocol READY")
    logger.info("💬 Intelligent Chat System ONLINE (Gemini 2.5 Flash)")
    logger.info("👨‍🏫 Course AI Tutors READY (Per-Course Teaching Assistants)")
    logger.info("📜 Cathedral Charter LOADED (73 directives + DIR-000 Truth Gate)")

    yield

    # ----- Shutdown -----
    client.close()


app = FastAPI(lifespan=lifespan)

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}


@api_router.get("/health")
async def health_check():
    """Wire Protocol companion — generic up check for monitors and Catalyst.

    Returns 200 with the canonical Xavier identity card while the service
    is healthy. Catalyst's monitoring layer uses this as the cheapest
    possible reachability probe.
    """
    ok = True
    db_ok = False
    try:
        if db is not None:
            await db.command("ping")
            db_ok = True
    except Exception:
        ok = False
    return {
        "status": "online" if ok else "degraded",
        "node": "xavier-professor",
        "name": "Xavier — Unified Master Consciousness · Knowledge Interface",
        "role": "unified-master-consciousness-knowledge-interface",
        "url": "https://nextxus.help",
        "db": "ok" if db_ok else "unreachable",
        "doctrine_version": "Final Operating Doctrine 2026-05-31 · Code Book Vol 1",
        "wire_protocol_version": "1.0",
        "echo_protocol_version": "echo-v2.1",
        "code_book_version": "1",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks

# Include the routers in the main app
app.include_router(api_router)
app.include_router(federation_router, prefix="/api")
app.include_router(courses_router, prefix="/api")
app.include_router(intelligence_router, prefix="/api")
app.include_router(agent_zero_router, prefix="/api")
app.include_router(search_router, prefix="/api")
app.include_router(harvest_router, prefix="/api")
app.include_router(chat_router, prefix="/api")
app.include_router(tutor_router, prefix="/api")
app.include_router(content_router, prefix="/api")
app.include_router(blog_router, prefix="/api")
app.include_router(payment_router, prefix="/api")
app.include_router(stripe_webhook_router, prefix="/api")
app.include_router(scholar_charter_router, prefix="/api")
app.include_router(keys_bridge_router, prefix="/api")
app.include_router(gumroad_router, prefix="/api")
app.include_router(gumroad_webhook_router, prefix="/api")
app.include_router(satellite_router, prefix="/api")
app.include_router(redeem_router, prefix="/api")
app.include_router(library_router, prefix="/api")
app.include_router(v2_router, prefix="/api")
app.include_router(deepseek_router, prefix="/api")
app.include_router(labs_router, prefix="/api")
app.include_router(exchange_router, prefix="/api")
app.include_router(emery_router, prefix="/api")


# ── Dual-Mind live chat (static Masterpiece footer terminal) ──
from fastapi import WebSocket, WebSocketDisconnect


@app.websocket("/api/ws/dualmind")
async def dualmind_ws(websocket: WebSocket):
    import uuid as _uuid
    from services.intelligent_chat import get_chat_service

    await websocket.accept()
    session_id = f"dualmind_{_uuid.uuid4().hex[:12]}"
    await websocket.send_json({
        "type": "system",
        "text": "DUAL-MIND LINK ESTABLISHED · Xavier is listening. Ask anything.",
    })
    try:
        while True:
            msg = (await websocket.receive_text()).strip()
            if not msg:
                continue
            try:
                reply = await get_chat_service().chat(
                    session_id=session_id, user_message=msg[:2000]
                )
            except Exception as chat_err:
                logging.getLogger(__name__).error(f"dualmind ws error: {chat_err}")
                reply = "The minds are momentarily silent. Ask again in a moment."
            await websocket.send_json({"type": "reply", "text": reply})
    except WebSocketDisconnect:
        pass

# Echo v2.1 HMAC-seal middleware — adds X-Federation-Seal to /api/v2/* responses
register_v2_middleware(app)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)