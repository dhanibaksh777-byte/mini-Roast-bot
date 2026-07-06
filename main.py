from fastapi import FastAPI
from groq_client import get_roast
from schemas import RoastRequest


app = FastAPI()


@app.post("/chat")
def chat(request : RoastRequest):
    message = request.query
    Response = get_roast(message)
    return {"reply" : Response}


