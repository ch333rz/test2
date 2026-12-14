from fastapi import FastAPI, HTTPException
import openai

app = FastAPI()

# CRITICAL: Use YOUR Stripe test key (no real money)
STRIPE_TEST_KEY = "sk_test_51M7qX...YOUR_SECRET_KEY_HERE..."  # Get from Stripe dashboard

@app.post("/chat")
async def chat_endpoint(message: str):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": message}],
            max_tokens=500
        )
        return {"answer": response.choices[0].message.content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
