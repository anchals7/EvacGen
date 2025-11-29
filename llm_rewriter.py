"""
LLM Rewriter for EvacGen MVP
Converts structured evacuation steps into clear, cohesive, human-readable instructions.
Uses Google Gemini API (free tier).
"""

import os
import google.generativeai as genai
from typing import Dict, Optional, List

# Prioritized list of models to try (free tier compatible)
# Ordered by preference: newer/better models first
GEMINI_MODEL_FALLBACKS: List[str] = [
    # Best options - newer flash models (fast and efficient)
    "gemini-2.5-flash-preview-09-2025",
    "gemini-2.5-flash-lite-preview-09-2025",
    "gemini-2.5-flash-lite",
    "gemini-flash-latest",
    "gemini-flash-lite-latest",
    
    # Gemini 2.0 models (stable)
    "gemini-2.0-flash",
    "gemini-2.0-flash-001",
    "gemini-2.0-flash-lite",
    "gemini-2.0-flash-lite-001",
    "gemini-2.0-flash-lite-preview",
    "gemini-2.0-flash-lite-preview-02-05",
    
    # Pro models (if available, may have rate limits)
    "gemini-2.5-pro",
    "gemini-pro-latest",
    
    # Fallback to any available model
    "gemini-2.5-flash",
]


def initialize_gemini(api_key: Optional[str] = None, model_name: Optional[str] = None, try_fallbacks: bool = True) -> List[str]:
    """
    Get list of Gemini models to try, with automatic fallback to working models.
    
    Args:
        api_key: Gemini API key. If None, reads from GEMINI_API_KEY environment variable.
        model_name: Gemini model name. If None, reads from GEMINI_MODEL environment variable,
                    or tries fallback list.
        try_fallbacks: If True and model_name fails, try fallback models automatically.
    
    Returns:
        List of model names to try in order
    """
    api_key = api_key or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "Gemini API key not found. Please set GEMINI_API_KEY environment variable "
            "or pass api_key parameter. Get your key at: https://makersuite.google.com/app/apikey"
        )
    
    genai.configure(api_key=api_key)
    
    # Get model name from parameter, env var, or fallback list
    if model_name:
        models_to_try = [model_name]
    else:
        env_model = os.getenv("GEMINI_MODEL")
        if env_model:
            models_to_try = [env_model]
        else:
            models_to_try = GEMINI_MODEL_FALLBACKS.copy()
    
    # If try_fallbacks is True and we have a specific model, add fallbacks
    if try_fallbacks and len(models_to_try) == 1:
        models_to_try.extend([m for m in GEMINI_MODEL_FALLBACKS if m not in models_to_try])
    
    # Return the list of models to try - actual model creation happens during generate_content
    # This avoids unnecessary API calls during initialization
    return models_to_try


def rewrite_with_llm(structured: Dict, api_key: Optional[str] = None, model_name: Optional[str] = None, try_fallbacks: bool = True) -> str:
    """
    Rewrite structured evacuation steps into clear, cohesive instructions using LLM.
    
    Args:
        structured: Dictionary containing hazard, severity, and steps from rule engine
        api_key: Optional Gemini API key
    
    Returns:
        Rewritten, polished evacuation instructions as a string
    """
    hazard = structured["hazard"].replace("_", " ").title()
    severity = structured["severity"].upper()
    steps = structured["steps"]
    
    # Create prompt for LLM
    prompt = f"""Rewrite the following evacuation instructions to be clear, friendly, and actionable. 
Combine redundant steps, keep order logical, and emphasize important actions first.
Make the instructions easy to follow and prioritize safety-critical actions.

Hazard: {hazard}
Severity: {severity}

Raw Steps:
{chr(10).join([f'{i+1}. {s}' for i, s in enumerate(steps)])}

Please provide a rewritten version that:
1. Combines similar or redundant instructions
2. Orders steps logically (most critical first)
3. Uses clear, concise language
4. Maintains all important safety information
5. Is formatted as a numbered list

Return only the rewritten instructions, no additional commentary."""

    # Try models in order until one works
    models_to_try = initialize_gemini(api_key, model_name, try_fallbacks)
    last_error = None
    
    for model_name_attempt in models_to_try:
        try:
            # Create model instance for this attempt
            model_instance = genai.GenerativeModel(model_name_attempt)
            
            # Try to generate content
            response = model_instance.generate_content(prompt)
            
            # Handle different response formats
            text = None
            try:
                # Try the simple accessor first
                if hasattr(response, 'text') and response.text:
                    text = response.text
            except Exception:
                # If that fails, try accessing via candidates
                try:
                    if hasattr(response, 'candidates') and response.candidates:
                        if hasattr(response.candidates[0], 'content'):
                            if hasattr(response.candidates[0].content, 'parts'):
                                text = response.candidates[0].content.parts[0].text
                            elif hasattr(response.candidates[0].content, 'text'):
                                text = response.candidates[0].content.text
                except Exception:
                    pass
            
            if text:
                # Success! If we used a fallback, optionally log it
                if model_name_attempt != models_to_try[0] and try_fallbacks:
                    print(f"ℹ️  Using fallback model: {model_name_attempt}")
                return text.strip()
            else:
                # No text extracted, try next model
                raise ValueError("Could not extract text from response")
                
        except Exception as e:
            last_error = e
            # Continue to next model in fallback list
            continue
    
    # If all models failed, return fallback formatted steps
    if last_error:
        print(f"⚠️  All Gemini models failed, using formatted steps. Last error: {str(last_error)[:100]}")
    return f"Evacuation Instructions for {hazard} (Severity: {severity}):\n\n" + \
           "\n".join([f"{i+1}. {step}" for i, step in enumerate(steps[:-1])])  # Exclude severity note


def rewrite_with_llm_fallback(structured: Dict) -> str:
    """
    Fallback function that formats steps without LLM (for testing or when API is unavailable).
    
    Args:
        structured: Dictionary containing hazard, severity, and steps
    
    Returns:
        Formatted evacuation instructions
    """
    hazard = structured["hazard"].replace("_", " ").title()
    severity = structured["severity"].upper()
    steps = structured["steps"]
    
    # Remove severity note from steps list for cleaner output
    clean_steps = [s for s in steps if not s.startswith("Severity Level")]
    
    formatted = f"Evacuation Instructions for {hazard} (Severity: {severity})\n\n"
    formatted += "\n".join([f"{i+1}. {step}" for i, step in enumerate(clean_steps)])
    
    return formatted

