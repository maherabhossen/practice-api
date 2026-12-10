from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

RATES = {"BD": 60, "IN": 150}

def error(message):
    return JSONResponse({"error": message}, status_code=400)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/shipping-cost")
async def shipping_cost(request: Request):
    # 1. read the body safely
    try:
        body = await request.json()
    except Exception:
        return error("invalid weight")
    if not isinstance(body, dict):
        return error("invalid weight")

    # 2. check weight (first, because the spec lists it first)
    weight = body.get("weight_kg")
    if isinstance(weight, bool) or not isinstance(weight, (int, float)):
        return error("invalid weight")
    if weight <= 0 or weight > 50:
        return error("invalid weight")

    # 3. check country
    country = body.get("country")
    if not isinstance(country, str) or country not in RATES:
        return error("unsupported country")

    # 4. apply the rules
    cost = weight * RATES[country]
    if weight > 20:
        cost += 100

    return {"cost": cost, "currency": "BDT"}