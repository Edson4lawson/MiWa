from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS for frontend interaction
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock planner simple
class SimpleMiWaPlanner:
    def __init__(self):
        self.zones = ["Cotonou", "Ouidah", "Grand-Popo", "Abomey", "Natitingou", "Porto-Novo", "Parakou"]
        self.categories = ["adventure", "beach", "culture", "nature", "history", "business", "luxury", "religion"]
            
    def generate_plan(self, budget: float, duration: int, preferences: list, travelers: int = 1, premium: bool = False, intensity: str = "balanced", mobility: str = "fixed", surprise_me: bool = False):
        import random
        
        days = []
        
        for day_num in range(1, duration + 1):
            activities = []
            
            slots = {"calm": 2, "balanced": 3, "high": 4}.get(intensity, 3)
            
            for slot in range(slots):
                activity = {
                    "id": f"activity_{day_num}_{slot}",
                    "title": random.choice([
                        "Visite du Musée d'Histoire",
                        "Découverte de la Porte du Non-Retour",
                        "Balade sur la plage de Grand-Popo",
                        "Exploration des palais royaux d'Abomey",
                        "Marché de Dantokpa",
                        "Temple de Pythons",
                        "Cascade de Kota",
                        "Village lacustre de Ganvié"
                    ]),
                    "description": f"Activité passionnante à découvrir au Bénin",
                    "location": random.choice(self.zones),
                    "coordinates": {
                        "lat": random.uniform(6.0, 10.5),
                        "lng": random.uniform(1.0, 3.5)
                    },
                    "time": f"{9 + slot * 3}:00",
                    "duration": random.choice([60, 90, 120]),
                    "type": random.choice(preferences) if preferences else random.choice(self.categories),
                    "price": random.randint(20, 100),
                    "rating": round(random.uniform(3.5, 5.0), 1),
                    "isPremium": premium and random.random() > 0.7
                }
                activities.append(activity)
            
            day_data = {
                "day": day_num,
                "title": f"Jour {day_num}",
                "date": f"2024-03-{day_num:02d}",
                "activities": activities,
                "total_cost": sum(a["price"] for a in activities),
                "estimated_time": sum(a["duration"] for a in activities)
            }
            days.append(day_data)
        
        total_cost = sum(day["total_cost"] for day in days)
        
        result = {
            "summary": {
                "total_budget": budget,
                "estimated_cost": total_cost,
                "duration": duration,
                "travelers": travelers,
                "premium": premium,
                "intensity": intensity,
                "mobility": mobility,
                "base_zone": random.choice(self.zones),
                "total_activities": sum(len(day["activities"]) for day in days),
                "estimated_time": sum(day["estimated_time"] for day in days)
            },
            "days": days,
            "budget_breakdown": {
                "activities": total_cost * 0.6,
                "accommodation": total_cost * 0.3,
                "transport": total_cost * 0.1
            },
            "success": True
        }
        
        return result

planner = SimpleMiWaPlanner()

@app.post("/api/plan")
async def get_plan(
    budget: float = Body(...),
    duration: int = Body(...),
    preferences: list = Body(...),
    travelers: int = Body(1),
    premium: bool = Body(False),
    intensity: str = Body("balanced"),
    mobility: str = Body("fixed"),
    surprise_me: bool = Body(False)
):
    try:
        result = planner.generate_plan(
            total_budget=budget,
            duration=duration,
            preferences=preferences,
            travelers=travelers,
            premium=premium,
            intensity=intensity,
            mobility=mobility,
            surprise_me=surprise_me
        )
        
        return result
        
    except Exception as e:
        return {
            "error": f"Erreur lors de la génération du plan: {str(e)}",
            "success": False
        }

@app.get("/")
async def root():
    return {"message": "MiWa AI Planner API - Simple Version", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "planner": "simple"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
