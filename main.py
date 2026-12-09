from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/discount")
def discount(body: dict):
    if body.get("coupon") == "SAVE10":
        return {"final_price": body["price"] * 0.9}
    return JSONResponse({"error": "invalid coupon"}, status_code=400)