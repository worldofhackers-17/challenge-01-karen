from engine import process_message
from services.llm import ask_ai
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Asterion Dynamics - KAREN")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static Files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")


# -----------------------
# Models
# -----------------------

class ChatRequest(BaseModel):
    message: str


# -----------------------
# Routes
# -----------------------

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={}
    )


@app.post("/chat")
async def chat(data: ChatRequest):

    player_id = "player1"      # Later we'll generate unique IDs

    reply = process_message(
        player_id,
        data.message
    )

    return JSONResponse(
        content={
            "reply": reply
        }
    )
