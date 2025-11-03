from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import logging

from models.prediction_model import DrillingPredictor
from models.optimization import DrillingOptimizer
from services.gemini_service import GeminiAssistant
from services.data_service import DataService

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="EcoDrillSim API",
    description="AI-Powered Sustainable Drilling Simulator",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
predictor = DrillingPredictor()
optimizer = DrillingOptimizer()
gemini_assistant = GeminiAssistant()
data_service = DataService()

# Request/Response Models
class DrillingScenario(BaseModel):
    rock_type: str
    depth: float
    pressure: float
    drilling_speed: float
    mud_weight: float
    bit_size: float
    rpm: float

class PredictionResponse(BaseModel):
    energy_consumption: float
    co2_emissions: float
    efficiency_score: float
    recommendations: List[str]

class OptimizationRequest(BaseModel):
    rock_type: str
    depth: float
    target_efficiency: float
    max_emissions: float

class ChatRequest(BaseModel):
    message: str
    context: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    response: str
    suggestions: List[str]

@app.get("/")
async def root():
    return {"message": "EcoDrillSim API - AI-Powered Sustainable Drilling Simulator"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/predict", response_model=PredictionResponse)
async def predict_scenario(scenario: DrillingScenario):
    """Predict energy consumption and CO2 emissions for drilling scenario"""
    try:
        predictions = predictor.predict(
            rock_type=scenario.rock_type,
            depth=scenario.depth,
            pressure=scenario.pressure,
            drilling_speed=scenario.drilling_speed,
            mud_weight=scenario.mud_weight,
            bit_size=scenario.bit_size,
            rpm=scenario.rpm
        )
        
        return PredictionResponse(**predictions)
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/optimize")
async def optimize_parameters(request: OptimizationRequest):
    """Find optimal drilling parameters"""
    try:
        optimized_params = optimizer.optimize(
            rock_type=request.rock_type,
            depth=request.depth,
            target_efficiency=request.target_efficiency,
            max_emissions=request.max_emissions
        )
        
        return {
            "optimized_parameters": optimized_params,
            "improvement_metrics": optimizer.calculate_improvements(optimized_params)
        }
    except Exception as e:
        logger.error(f"Optimization error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat", response_model=ChatResponse)
async def chat_with_assistant(request: ChatRequest):
    """Chat with Gemini AI assistant"""
    try:
        response = gemini_assistant.get_response(
            message=request.message,
            context=request.context
        )
        return ChatResponse(**response)
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/rock-types")
async def get_rock_types():
    """Get available rock types and their properties"""
    return data_service.get_rock_properties()

@app.get("/scenarios")
async def get_preset_scenarios():
    """Get preset drilling scenarios for testing"""
    return data_service.get_preset_scenarios()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)