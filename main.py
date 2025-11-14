
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI,Request
from pyngrok import ngrok
import uvicorn
import requests
from os import getenv
from contextlib import asynccontextmanager
from src.recipes_agent import RecipesAgent,LLMs

NGROK_AUTH_TOKEN = getenv("NGROK_AUTH_TOKEN")  #https://dashboard.ngrok.com/get-started/your-authtoken
VERIFY_TOKEN = getenv('VERIFY_TOKEN')
ACCESS_TOKEN = getenv('ACCESS_TOKEN')
PHONE_NUMBER_ID = getenv('PHONE_NUMBER_ID')
APPLICATION_PORT = 5000

@asynccontextmanager
async def lifespan(app: FastAPI):
    ngrok.set_auth_token(NGROK_AUTH_TOKEN)
    public_url = ngrok.connect(APPLICATION_PORT)
    print(f"Ngrok tunnel \"{public_url}\" -> 'http://127.0.0.1:{APPLICATION_PORT}'")
    yield

    ngrok.disconnect(public_url)
    print("Ngrok tunnel closed")

app = FastAPI(lifespan=lifespan)

@app.get('/')
async def root():
    return {'msg':'welcome to reipes recommendations!'}

@app.get("/webhook")
async def verify(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return int(challenge)
    return {"status": "error"}


@app.post("/webhook")
async def webhook(request: Request):
    try:
        data = await request.json()
        message = data['entry'][0]['messaging'][0]

        sender_id = message["sender"]["id"]
        text = message["message"].get("text", "")
        try:
            response = await call_agent(text)
        except Exception as e:
            print("Error inside call_agent:", e)
            error_message = "Sorry, something went wrong while processing your request."
            send_messenger_message(sender_id, error_message)
            return {"status": "error-handled"}
        send_messenger_message(sender_id, response)
        return {"status": "ok"}
    except Exception as e:
        print("Fatal webhook error:", e)
        return {"status": "webhook-parsed-error"}

def send_messenger_message(user_id, text):
    url = "https://graph.facebook.com/v21.0/me/messages"
    params = { "access_token": ACCESS_TOKEN }
    payload = {
        "recipient": { "id": user_id },
        "message": { "text": text }
    }
    requests.post(url, params=params, json=payload)


# Whatsapp setup
# @app.post("/webhook")
# async def webhook(request: Request):
#     data = await request.json()
#     print(data)
#     message = data['entry'][0]['changes'][0]['value']['messages'][0]
#     from_number = message["from"]

#     text = message['text']['body']

#     response = await call_agent(text)
#     send_whatsapp_message(from_number, response)
#     return {"status": "ok"}

# def send_whatsapp_message(to: str, text: str):
#     url = f"https://graph.facebook.com/v22.0/{PHONE_NUMBER_ID}/messages"
#     headers = {
#         "Authorization": f"Bearer {ACCESS_TOKEN}",
#         "Content-Type": "application/json"
#     }
#     payload = {
#         "messaging_product": "whatsapp",
#         "to": to,
#         "type": "text",
#         "text": {"body": text}
#     }
#     r = requests.post(url, headers=headers, json=payload)
#     print(r.json())

async def call_agent(query:str):
    print(f'calling agent with query: {query}')
    recipes_agent = RecipesAgent( LLMs() )
    res= await recipes_agent.invoke_agent(query)
    return res['messages'][-1].content



if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=APPLICATION_PORT, reload=True)


