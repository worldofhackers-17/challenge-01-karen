from uuid import uuid4

from fastapi import FastAPI, Request, Cookie
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from engine import process_message
from session import players, get_player


app = FastAPI(title="Asterion Dynamics - KAREN")


# ==========================================================
# CORS
# ==========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================================
# Static
# ==========================================================

app.mount("/static", StaticFiles(directory="static"), name="static")


# ==========================================================
# Templates
# ==========================================================

templates = Jinja2Templates(directory="templates")


# ==========================================================
# Models
# ==========================================================

class ChatRequest(BaseModel):
    message: str


# ==========================================================
# Home
# ==========================================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={}
    )

# ==========================================================
# Chat
# ==========================================================

@app.post("/chat")
async def chat(
    data: ChatRequest,
    player_id: str | None = Cookie(default=None)
):

    new_player = False

    if player_id is None:
        player_id = str(uuid4())
        new_player = True

    reply = process_message(
        player_id,
        data.message
    )

    response = JSONResponse(
        content={
            "reply": reply
        }
    )

    if new_player:
        response.set_cookie(
            key="player_id",
            value=player_id,
            httponly=True,
            samesite="lax"
        )

    return response


# ==========================================================
# Reset (Development Only)
# ==========================================================

@app.post("/reset")
async def reset(
    player_id: str | None = Cookie(default=None)
):

    if player_id and player_id in players:
        del players[player_id]

    response = JSONResponse(
        content={
            "status": "reset"
        }
    )

    response.delete_cookie("player_id")

    return response


# ==========================================================
# Debug (Development Only)
# ==========================================================

@app.get("/debug")
async def debug(
    player_id: str | None = Cookie(default=None)
):

    if player_id is None:
        return {
            "player": None
        }

    return get_player(player_id)
