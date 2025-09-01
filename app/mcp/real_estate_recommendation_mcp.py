from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Real Estate MCP Server", version="0.1.0")

class Query(BaseModel):
    district: str
    max_price: int

@app.post("/recommend")
def recommend(q: Query):
    return {
        "district": q.district,
        "max_price": q.max_price,
        "recommendations": [
            {"name": "강남구 ○○아파트", "price": 950000000, "size": "59m²"},
            {"name": "송파구 △△아파트", "price": 870000000, "size": "84m²"}
        ]
    }

def run_server():
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    run_server()
