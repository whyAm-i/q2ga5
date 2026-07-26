from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from mangum import Mangum

app = FastAPI(
    title="Proration Calculator API",
    version="1.0.0"
)


class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: int
    days_in_actual_month: int
    spec: str


class ProrationResponse(BaseModel):
    charge: float


@app.get("/")
def health():
    return {
        "status": "ok",
        "message": "Proration Calculator API"
    }


@app.post("/")
def calculate(req: ProrationRequest):
    difference = req.new_price - req.old_price

    if req.spec == "v1":
        divisor = 30

    elif req.spec == "v2":
        if req.days_in_actual_month <= 0:
            raise HTTPException(
                status_code=400,
                detail="days_in_actual_month must be greater than zero"
            )
        divisor = req.days_in_actual_month

    else:
        raise HTTPException(
            status_code=400,
            detail="spec must be either 'v1' or 'v2'"
        )

    charge = difference * (req.days_remaining / divisor)

    return ProrationResponse(charge=charge)


handler = Mangum(app)
