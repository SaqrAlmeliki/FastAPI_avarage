from fastapi import FastAPI, Query
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

class AVGoutput(BaseModel):
    avg: float
    Apprecition: str

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/", response_model=AVGoutput)
def cul_avg(
    d1: float = Query(..., ge=0, le=100),
    d2: float = Query(..., ge=0, le=100),
    d3: float = Query(..., ge=0, le=100),
    d4: float = Query(..., ge=0, le=100),
    d5: float = Query(..., ge=0, le=100),
    d6: float = Query(..., ge=0, le=100),
):
    s = (d1 + d2 + d3 + d4 + d5 + d6) / 6
    if s >= 90:
        mass = "ممتاز"
    elif s >= 75:
        mass = "جيد جدا"
    elif s >= 60:
        mass = "جيد"
    elif s >= 50:
        mass = "مقبول"
    else:
        mass = "راسب"
    return AVGoutput(avg=s, Apprecition=mass)
