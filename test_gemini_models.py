"""
Test script to check which Gemini models your API key has access to.
This helps identify which models work with your free tier.
"""

import os
import sys
import google.generativeai as genai
from google.generativeai import types

def test_gemini_models():
    """Test which Gemini models are available with your API key."""
    
    print("🔍 Testing Gemini API Access")
    print("=" * 60)
    
    # Check for API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        # Try reading from .env file
        try:
            with open('.env', 'r') as f:
                for line in f:
                    if line.startswith('GEMINI_API_KEY='):
                        api_key = line.split('=', 1)[1].strip()
                        break
        except FileNotFoundError:
            pass
        
        if not api_key:
            print("❌ GEMINI_API_KEY not found!")
            print("\nPlease set your API key:")
            print("  1. Create a .env file with: GEMINI_API_KEY=your-key")
            print("  2. Or set environment variable: $env:GEMINI_API_KEY='your-key'")
            return
    
    print(f"✅ API Key found: {api_key[:10]}...{api_key[-4:]}")
    print()
    
    # Configure Gemini
    try:
        genai.configure(api_key=api_key)
    except Exception as e:
        print(f"❌ Error configuring Gemini: {e}")
        return
    
    # List of common Gemini models to test
    models_to_test = [
        "gemini-pro",
        "gemini-1.5-pro",
        "gemini-1.5-flash",
        "gemini-1.5-pro-latest",
        "gemini-1.5-flash-latest",
        "gemini-pro-latest",
    ]
    
    print("📋 Testing Available Models:")
    print("-" * 60)
    
    available_models = []
    failed_models = []
    generate_models = []
    
    # First, try to list all available models
    print("\n1️⃣ Listing all available models...")
    try:
        models = genai.list_models()
        model_list = list(models)
        print(f"   Found {len(model_list)} total models")
        
        print("\n   Models that support generateContent:")
        for model in model_list:
            if 'generateContent' in model.supported_generation_methods:
                model_name = model.name.replace('models/', '')
                generate_models.append(model_name)
                print(f"   • {model_name}")
        
        if not generate_models:
            print("   ⚠️  No models found with generateContent support")
        else:
            print(f"\n   ✅ Found {len(generate_models)} models with generateContent support")
            # Add the actual available models to our test list (prioritize common ones)
            for model in generate_models:
                if any(x in model.lower() for x in ['gemini', 'flash', 'pro']):
                    if model not in models_to_test:
                        models_to_test.insert(0, model)  # Add to front
            # Also add first few from the list
            models_to_test.extend([m for m in generate_models[:10] if m not in models_to_test])
            
    except Exception as e:
        print(f"   ⚠️  Could not list models: {e}")
        print("   Will test individual models instead...")
    
    # Test each model individually
    print("\n2️⃣ Testing individual models with actual generation:")
    print("-" * 60)
    
    for model_name in models_to_test:
        print(f"\n   Testing: {model_name}...", end=" ")
        try:
            model = genai.GenerativeModel(model_name)
            
            # Try a simple generation
            response = model.generate_content(
                "Say 'Hello' in one word.",
                generation_config=types.GenerationConfig(
                    max_output_tokens=10,
                    temperature=0.1
                )
            )
            
            # Handle different response formats
            text = None
            try:
                # Try the simple accessor first
                if hasattr(response, 'text') and response.text:
                    text = response.text
            except Exception as e1:
                # If that fails, try accessing via candidates
                try:
                    if hasattr(response, 'candidates') and response.candidates:
                        if hasattr(response.candidates[0], 'content'):
                            if hasattr(response.candidates[0].content, 'parts'):
                                text = response.candidates[0].content.parts[0].text
                            elif hasattr(response.candidates[0].content, 'text'):
                                text = response.candidates[0].content.text
                except Exception as e2:
                    pass
            
            if text:
                print(f"✅ WORKS! (Response: '{text.strip()[:20]}')")
                if model_name not in available_models:
                    available_models.append(model_name)
            else:
                # Model exists but response format is different - still mark as available
                print(f"⚠️  Different response format (model exists)")
                if model_name not in available_models:
                    available_models.append(model_name)
                
        except Exception as e:
            error_msg = str(e)
            if "not found" in error_msg.lower() or "404" in error_msg or "does not exist" in error_msg.lower():
                print(f"❌ Not available")
            elif "quota" in error_msg.lower() or "429" in error_msg:
                print(f"⚠️  Quota exceeded (but model exists)")
                if model_name not in available_models:
                    available_models.append(model_name)
            elif "permission" in error_msg.lower() or "403" in error_msg:
                print(f"❌ No permission")
            elif "response.text" in error_msg or "quick accessor" in error_msg:
                # This error means the model works but response format is different
                print(f"⚠️  Different response format (model may work)")
                if model_name not in available_models:
                    available_models.append(model_name)
            else:
                print(f"❌ Error: {error_msg[:60]}")
            if model_name not in available_models:
                failed_models.append(model_name)
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    
    if available_models:
        print("\n✅ Available Models (you can use these):")
        for model in available_models:
            print(f"   • {model}")
    else:
        print("\n⚠️  No models successfully tested")
    
    if generate_models and not available_models:
        print("\n💡 Models found via list_models() (try these):")
        for model in generate_models[:10]:  # Show first 10
            print(f"   • {model}")
    
    if failed_models:
        print(f"\n❌ Models that failed or are not available:")
        for model in failed_models:
            print(f"   • {model}")
    
    # Recommendations
    print("\n" + "=" * 60)
    print("💡 RECOMMENDATIONS")
    print("=" * 60)
    
    if available_models:
        # Prefer newer models
        recommended = None
        for preferred in ["gemini-1.5-flash", "gemini-1.5-pro", "gemini-pro", "gemini-1.5-flash-latest", "gemini-1.5-pro-latest"]:
            if preferred in available_models:
                recommended = preferred
                break
        
        if not recommended:
            recommended = available_models[0]
        
        print(f"\n✅ Recommended model: {recommended}")
        print(f"\nAdd to your .env file:")
        print(f'   GEMINI_MODEL={recommended}')
        print(f"\nOr update llm_rewriter.py default to:")
        print(f'   model = genai.GenerativeModel("{recommended}")')
    elif generate_models:
        # If we found models via list but couldn't test them, suggest the first one
        recommended = generate_models[0]
        print(f"\n⚠️  Could not test models, but found via API:")
        print(f"   Try this model: {recommended}")
        print(f"\nAdd to your .env file:")
        print(f'   GEMINI_MODEL={recommended}')
    else:
        print("\n⚠️  Could not determine available models.")
        print("   Check your API key and tier limitations.")
        print("   Free tier typically supports: gemini-pro or gemini-1.5-flash")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    try:
        test_gemini_models()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
