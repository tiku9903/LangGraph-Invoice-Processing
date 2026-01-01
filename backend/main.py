# backend/main.py
import os
import sys
import logging
import asyncio
import inspect
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Dict

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Ensure backend folder is on path so local imports work when running this file directly
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("invoice-langgraph-backend")

app = FastAPI(title="Invoice LangGraph HITL - Backend", version="0.1.0")

# Allow CORS for frontend (vite/dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in prod restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- optional imports (will be provided in subsequent files) ---
# Import and mount human_review router if available.
try:
    # When the project is set up as described, this resolves to backend/api/human_review.py
    from api.human_review import router as human_review_router  # type: ignore

    app.include_router(human_review_router, prefix="/human-review", tags=["human-review"])
    logger.info("Mounted human_review router at /human-review")
except Exception as e:
    logger.warning("human_review router not available yet: %s", e)

# Import and mount invoices router if available.
try:
    from api.invoices import router as invoices_router  # type: ignore

    app.include_router(invoices_router, prefix="/invoices", tags=["invoices"])
    logger.info("Mounted invoices router at /invoices")
except Exception as e:
    logger.warning("invoices router not available yet: %s", e)


# --- Database initialization helper (graceful if db modules not yet present) ---
def init_db() -> None:
    """
    Try to initialize database tables. If db modules are not present yet,
    this logs a warning and continues (so the API can still run while you add files).
    """
    try:
        # expected: backend/db/database.py -> exports `engine`; backend/db/models.py -> exports `Base`
        from db.database import engine  # type: ignore
        from db.models import Base  # type: ignore

        logger.info("Creating DB tables (if not exist)...")
        Base.metadata.create_all(bind=engine)
        logger.info("DB initialization complete.")
    except Exception as exc:
        logger.warning("DB initialization skipped (modules missing or error): %s", exc)


# --- Health & quick info endpoints ---
@app.get("/", tags=["health"])
async def root() -> Dict[str, Any]:
    return {"status": "ok", "service": "invoice-langgraph-hitl-backend"}


@app.get("/health", tags=["health"])
async def health() -> Dict[str, str]:
    return {"status": "healthy"}


# --- Demo starter endpoint ---
@app.post("/start-demo", tags=["demo"])
async def start_demo() -> JSONResponse:
    """
    Endpoint to trigger the demo runner (run_demo.py). If the demo module is
    not present yet this returns a helpful message instead of erroring out.
    """
    try:
        # expected: backend/run_demo.py -> exposes `run_demo()` coroutine or function
        import run_demo as run_demo_module  # type: ignore

        # Allow run_demo to be either sync or async named function
        if hasattr(run_demo_module, "run_demo"):
            runner = getattr(run_demo_module, "run_demo")
            # If coroutine function, await it. If normal function, run in thread pool.
            if callable(runner):
                if inspect.iscoroutinefunction(runner):
                    # It's an async function
                    await runner()  # type: ignore
                else:
                    # It's a sync function - run it in thread pool to avoid blocking
                    loop = asyncio.get_event_loop()
                    with ThreadPoolExecutor() as executor:
                        await loop.run_in_executor(executor, runner)
                return JSONResponse({"ok": True, "message": "run_demo executed (check backend logs)."})
            else:
                return JSONResponse({"ok": False, "message": "`run_demo` is not callable."}, status_code=500)
        else:
            return JSONResponse(
                {"ok": False, "message": "run_demo module found but no run_demo() exported."},
                status_code=500,
            )
    except ModuleNotFoundError as mnfe:
        msg = (
            "Demo module not found. Add backend/run_demo.py with run_demo() function "
            "to use this endpoint."
        )
        logger.warning(msg + " (%s)", mnfe)
        return JSONResponse({"ok": False, "message": msg}, status_code=404)
    except Exception as exc:
        logger.exception("Error while running demo: %s", exc)
        return JSONResponse({"ok": False, "message": f"Error running demo: {exc}"}, status_code=500)


# --- Startup / Shutdown events ---
@app.on_event("startup")
async def on_startup() -> None:
    logger.info("Starting Invoice LangGraph HITL backend...")
    init_db()
    logger.info("Startup complete.")


@app.on_event("shutdown")
async def on_shutdown() -> None:
    logger.info("Shutting down Invoice LangGraph HITL backend...")


# --- quick utility: provide openapi redirect or info ---
@app.get("/info", tags=["health"])
async def info() -> Dict[str, Any]:
    return {
        "service": "invoice-langgraph-hitl-backend",
        "docs": "/docs",
        "redoc": "/redoc",
        "notes": "Add backend/api/human_review.py and backend/run_demo.py for full functionality.",
    }


# Entrypoint for running directly
if __name__ == "__main__":
    # If you run `python backend/main.py` this will start the uvicorn server.
    # Using default host/port for local dev.
    import uvicorn

    port = int(os.environ.get("BACKEND_PORT", 8000))
    host = os.environ.get("BACKEND_HOST", "0.0.0.0")
    logger.info(f"Launching uvicorn on {host}:{port} ...")
    uvicorn.run("main:app", host=host, port=port, reload=True)
