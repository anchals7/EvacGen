"""
FastAPI Backend for EvacGen MVP
Provides API endpoints for generating evacuation instructions.
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from typing import Optional
import os

from rules import generate_structured_steps, get_available_hazards
from llm_rewriter import rewrite_with_llm, rewrite_with_llm_fallback
from ml_models import load_models, UserClusterModel, ActionPrioritizationModel
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="EvacGen MVP",
    description="AI-Assisted Evacuation Instruction Generator with ML Predictions",
    version="2.0.0"
)

# Load ML models on startup (with fallback if not available)
ml_models_loaded = False
cluster_model = None
priority_model = None

try:
    cluster_model, priority_model = load_models()
    ml_models_loaded = True
    print("✅ ML models loaded successfully")
except Exception as e:
    print(f"⚠️  ML models not available: {e}")
    print("   Run 'python ml_models.py' to train models first")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint - serves the simple HTML frontend."""
    try:
        with open("simple_index.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        # Fallback to index.html if simple_index.html doesn't exist
        try:
            with open("index.html", "r", encoding="utf-8") as f:
                return HTMLResponse(content=f.read())
        except FileNotFoundError:
            return {"message": "EvacGen MVP API", "status": "running"}


@app.get("/styles.css")
async def get_css():
    """Serve CSS file."""
    try:
        with open("styles.css", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read(), media_type="text/css")
    except FileNotFoundError:
        return HTMLResponse(content="", status_code=404)


@app.get("/script.js")
async def get_js():
    """Serve JavaScript file."""
    try:
        with open("script.js", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read(), media_type="application/javascript")
    except FileNotFoundError:
        return HTMLResponse(content="", status_code=404)


@app.get("/api/hazards")
async def get_hazards():
    """Get list of available hazard types."""
    return {
        "hazards": get_available_hazards(),
        "count": len(get_available_hazards())
    }


@app.get("/api/evacuate")
async def get_instructions(
    hazard: str = Query(..., description="Type of hazard (e.g., earthquake, wildfire)"),
    severity: str = Query("medium", description="Severity level: low, medium, or high"),
    use_llm: bool = Query(True, description="Whether to use LLM rewriting")
):
    """
    Generate evacuation instructions for a given hazard and severity.
    
    Args:
        hazard: Type of hazard
        severity: Severity level (low, medium, high)
        use_llm: Whether to use LLM for rewriting (default: True)
    
    Returns:
        JSON response with hazard, severity, and instructions
    """
    # Validate severity
    severity_lower = severity.lower()
    if severity_lower not in ["low", "medium", "high"]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid severity. Must be 'low', 'medium', or 'high'. Got: {severity}"
        )
    
    try:
        # Generate structured steps
        structured = generate_structured_steps(hazard, severity_lower)
        
        # Rewrite with LLM or use fallback
        if use_llm:
            try:
                instructions = rewrite_with_llm(structured)
            except Exception as e:
                # Fallback to formatted steps if LLM fails
                instructions = rewrite_with_llm_fallback(structured)
        else:
            instructions = rewrite_with_llm_fallback(structured)
        
        return {
            "hazard": structured["hazard"],
            "severity": structured["severity"],
            "instructions": instructions,
            "raw_steps_count": structured["step_count"]
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating instructions: {str(e)}"
        )


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "api_key_configured": bool(os.getenv("GEMINI_API_KEY")),
        "ml_models_loaded": ml_models_loaded
    }


# Pydantic models for request bodies
class UserFeatures(BaseModel):
    preparedness_score: Optional[float] = 0.5
    risk_tolerance: Optional[float] = 0.5
    mobility_score: Optional[float] = 0.5


class MLPredictionRequest(BaseModel):
    hazard: str
    severity: str = "medium"
    user_context: Optional[str] = "house"
    user_features: Optional[UserFeatures] = None


@app.post("/api/predict_cluster")
async def predict_user_cluster(user_features: UserFeatures):
    """
    Predict user cluster based on personal features.
    
    Args:
        user_features: User preparedness, risk tolerance, and mobility scores
    
    Returns:
        Cluster assignment and description
    """
    if not ml_models_loaded:
        raise HTTPException(
            status_code=503,
            detail="ML models not available. Please train models first."
        )
    
    try:
        cluster_info = cluster_model.predict_cluster({
            "preparedness_score": user_features.preparedness_score,
            "risk_tolerance": user_features.risk_tolerance,
            "mobility_score": user_features.mobility_score
        })
        return cluster_info
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error predicting cluster: {str(e)}"
        )


@app.post("/api/predict_actions")
async def predict_actions(request: MLPredictionRequest):
    """
    Predict action priorities using ML models.
    
    Args:
        request: Hazard, severity, user context, and optional user features
    
    Returns:
        Risk score and ranked action priorities
    """
    if not ml_models_loaded:
        raise HTTPException(
            status_code=503,
            detail="ML models not available. Please train models first."
        )
    
    # Validate severity
    severity_lower = request.severity.lower()
    if severity_lower not in ["low", "medium", "high"]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid severity. Must be 'low', 'medium', or 'high'."
        )
    
    try:
        # Predict action priorities
        prediction = priority_model.predict_priorities(
            hazard=request.hazard.lower().replace(" ", "_"),
            severity=severity_lower,
            user_context=request.user_context.lower()
        )
        
        # Predict user cluster if features provided
        cluster_info = None
        if request.user_features:
            cluster_info = cluster_model.predict_cluster({
                "preparedness_score": request.user_features.preparedness_score,
                "risk_tolerance": request.user_features.risk_tolerance,
                "mobility_score": request.user_features.mobility_score
            })
        
        return {
            "hazard": request.hazard,
            "severity": severity_lower,
            "user_context": request.user_context,
            "risk_score": prediction["risk_score"],
            "actions": prediction["actions"],
            "cluster": cluster_info
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error predicting actions: {str(e)}"
        )


@app.post("/api/evacuate_ml")
async def get_instructions_ml(
    request: MLPredictionRequest,
    use_llm: bool = Query(True, description="Whether to use LLM rewriting"),
    combine_with_rules: bool = Query(True, description="Combine ML predictions with rule-based steps")
):
    """
    Generate evacuation instructions using ML predictions + rule-based system.
    Combines both approaches for comprehensive guidance.
    
    Args:
        request: Hazard, severity, user context, and optional user features
        use_llm: Whether to use LLM for rewriting
        combine_with_rules: Whether to combine ML predictions with rule-based steps
    
    Returns:
        Combined evacuation instructions with ML insights
    """
    # Validate severity
    severity_lower = request.severity.lower()
    if severity_lower not in ["low", "medium", "high"]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid severity. Must be 'low', 'medium', or 'high'."
        )
    
    try:
        result = {
            "hazard": request.hazard,
            "severity": severity_lower,
            "user_context": request.user_context,
            "ml_enabled": ml_models_loaded
        }
        
        # Get rule-based instructions
        structured = generate_structured_steps(request.hazard, severity_lower)
        
        # Get ML predictions if available
        ml_predictions = None
        if ml_models_loaded:
            try:
                ml_predictions = priority_model.predict_priorities(
                    hazard=structured["hazard"],
                    severity=severity_lower,
                    user_context=request.user_context.lower()
                )
                
                # Predict cluster if user features provided
                if request.user_features:
                    cluster_info = cluster_model.predict_cluster({
                        "preparedness_score": request.user_features.preparedness_score,
                        "risk_tolerance": request.user_features.risk_tolerance,
                        "mobility_score": request.user_features.mobility_score
                    })
                    result["cluster"] = cluster_info
                
                result["risk_score"] = ml_predictions["risk_score"]
                result["ml_actions"] = ml_predictions["actions"]
            except Exception as e:
                print(f"ML prediction error: {e}")
        
        # Generate final instructions
        if combine_with_rules and ml_predictions:
            # Combine rule-based steps with ML priorities
            # Map ML actions to rule-based steps (simplified mapping)
            combined_steps = structured["steps"][:-1]  # Exclude severity note
            
            # Add ML insights
            result["ml_prioritized"] = True
            result["raw_steps"] = combined_steps
            result["ml_priorities"] = ml_predictions["actions"]
        else:
            result["raw_steps"] = structured["steps"]
        
        # LLM rewrite if requested
        if use_llm:
            try:
                instructions = rewrite_with_llm(structured)
                result["instructions"] = instructions
            except Exception as e:
                instructions = rewrite_with_llm_fallback(structured)
                result["instructions"] = instructions
        else:
            result["instructions"] = rewrite_with_llm_fallback(structured)
        
        return result
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating instructions: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

