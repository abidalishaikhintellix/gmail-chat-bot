from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/")
async def chatbot(req: Request):
    body = await req.json()
    
    user_message = body.get("message", {}).get("text", "").lower()
    
    # Default reply
    reply = "I didn't understand 😅"

    if user_message == "hi":
        reply = "Hello bro 👋"
    elif user_message == "help":
        reply = "Commands: hi, help"
    elif user_message == "bye":
        reply = "Goodbye bro 👋"

    return {"text": reply}