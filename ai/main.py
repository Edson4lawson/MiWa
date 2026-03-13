from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from planner import MiWaPlanner
from typing import List, Optional

app = FastAPI()

# Enable CORS for frontend interaction
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

import os

# Initialize the planner with SQLite database path
# Initialize the planner with MySQL configuration
db_config = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "MIWa",
    "port": 3306
}
planner = MiWaPlanner(db_config)

@app.post("/plan")
async def get_plan(
    budget: float = Body(...),
    duration: int = Body(...),
    preferences: List[str] = Body(...),
    travelers: int = Body(1),
    premium: bool = Body(False),
    intensity: str = Body("balanced"),
    mobility: str = Body("fixed")
):
    """
    Endpoint principal pour générer un itinéraire intelligent.
    Prend en compte le budget, la durée et les préférences.
    """
    try:
        plan = planner.generate_plan(
            total_budget=budget, 
            duration=duration, 
            preferences=preferences, 
            travelers=travelers,
            premium=premium, 
            intensity=intensity,
            mobility=mobility
        )
        return plan
    except Exception as e:
        return {"error": str(e)}

@app.get("/health")
async def health():
    return {"status": "MiWa AI Core is Online"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
