from fastapi import FastAPI, Request, Form
from twilio.twiml.messaging_response import MessagingResponse
from dotenv import load_dotenv
from fastapi.responses import Response

load_dotenv()
app = FastAPI()

@app.post("/webhook")
async def webhook(Body: str = Form(...), From: str = Form(...)):
    incoming = Body
    sender = From
    print(f"Message from {sender}: {incoming}")

    # For now — just echo it back
    resp = MessagingResponse()
    resp.message(f"You said: {incoming}")
    return Response(content=str(resp), media_type="application/xml")
@app.get("/webhook")
async def webhook_get():
    return {"message": "This endpoint only accepts POST requests for WhatsApp webhook."}