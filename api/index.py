from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: int
    days_in_actual_month: int
    spec: str


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/")
def calculate(req: ProrationRequest):
    diff = req.new_price - req.old_price

    if req.spec == "v1":
        divisor = 30
    elif req.spec == "v2":
        divisor = req.days_in_actual_month
    else:
        return {"error": "Invalid spec"}

    return {
        "charge": diff * (req.days_remaining / divisor)
    }
