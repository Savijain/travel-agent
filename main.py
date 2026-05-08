from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Travel agent running 🚀"}

@app.post("/plan")
def plan_trip(user_input: str):
    return {
        "message": "Trip planned",
        "input": user_input,
        "itinerary": {
            "day_1": ["Cafe hopping", "Beach sunset"]
        }
    }