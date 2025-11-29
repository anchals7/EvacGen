"""
Quick test script to verify your EvacGen setup.
Run this after installation to check if everything is configured correctly.
"""

import os
import sys
from pathlib import Path

def check_python_packages():
    """Check if required Python packages are installed."""
    print("📦 Checking Python packages...")
    # Map package names to their import names
    package_imports = {
        'fastapi': 'fastapi',
        'uvicorn': 'uvicorn',
        'google.generativeai': 'google.generativeai',  # Import name is different from pip name
        'pandas': 'pandas',
        'numpy': 'numpy',
        'sklearn': 'sklearn',
        'pydantic': 'pydantic'
    }
    missing = []
    for package_name, import_name in package_imports.items():
        try:
            __import__(import_name)
            print(f"  ✅ {package_name}")
        except ImportError:
            print(f"  ❌ {package_name} - MISSING")
            missing.append(package_name)
    return len(missing) == 0

def check_env_file():
    """Check if .env file exists and has API key."""
    print("\n🔑 Checking environment configuration...")
    env_path = Path('.env')
    if env_path.exists():
        with open(env_path, 'r') as f:
            content = f.read()
            if 'GEMINI_API_KEY' in content and 'your-actual-api-key' not in content:
                print("  ✅ .env file exists with API key")
                return True
            else:
                print("  ⚠️  .env file exists but API key may not be set correctly")
                return False
    else:
        # Check environment variable
        if os.getenv('GEMINI_API_KEY'):
            print("  ✅ GEMINI_API_KEY environment variable is set")
            return True
        else:
            print("  ❌ .env file not found and GEMINI_API_KEY not set")
            print("     Create .env file with: GEMINI_API_KEY=your-key")
            return False

def check_ml_data():
    """Check if ML training data exists."""
    print("\n📊 Checking ML data...")
    data_dir = Path('ml_data')
    if data_dir.exists():
        users_file = data_dir / 'users.csv'
        actions_file = data_dir / 'hazard_actions.csv'
        if users_file.exists() and actions_file.exists():
            print("  ✅ ML training data found")
            return True
        else:
            print("  ⚠️  ml_data/ directory exists but files are missing")
            print("     Run: python ml_data_generator.py")
            return False
    else:
        print("  ⚠️  ML data not found (optional)")
        print("     Run: python ml_data_generator.py")
        return None  # Optional

def check_ml_models():
    """Check if ML models are trained."""
    print("\n🤖 Checking ML models...")
    models_dir = Path('ml_models')
    if models_dir.exists():
        cluster_model = models_dir / 'user_cluster_model.pkl'
        priority_model = models_dir / 'action_priority_model.pkl'
        if cluster_model.exists() and priority_model.exists():
            print("  ✅ ML models found")
            return True
        else:
            print("  ⚠️  ml_models/ directory exists but models are missing")
            print("     Run: python ml_models.py")
            return False
    else:
        print("  ⚠️  ML models not found (optional)")
        print("     Run: python ml_models.py")
        return None  # Optional

def check_node_modules():
    """Check if Node.js dependencies are installed."""
    print("\n⚛️  Checking React dependencies...")
    node_modules = Path('node_modules')
    if node_modules.exists():
        react = node_modules / 'react'
        if react.exists():
            print("  ✅ Node modules found")
            return True
        else:
            print("  ⚠️  node_modules/ exists but React not found")
            print("     Run: npm install")
            return False
    else:
        print("  ⚠️  Node modules not found (optional for React)")
        print("     Run: npm install")
        return None  # Optional

def test_imports():
    """Test if main modules can be imported."""
    print("\n🔍 Testing module imports...")
    try:
        from rules import generate_structured_steps
        from llm_rewriter import rewrite_with_llm_fallback
        print("  ✅ Core modules import successfully")
        
        # Test rule engine
        result = generate_structured_steps("earthquake", "high")
        if result and "steps" in result:
            print("  ✅ Rule engine works")
            return True
        else:
            print("  ❌ Rule engine test failed")
            return False
    except Exception as e:
        print(f"  ❌ Import error: {e}")
        return False

def main():
    print("🧪 EvacGen Setup Verification")
    print("=" * 50)
    
    results = {
        'packages': check_python_packages(),
        'env': check_env_file(),
        'ml_data': check_ml_data(),
        'ml_models': check_ml_models(),
        'node_modules': check_node_modules(),
        'imports': test_imports()
    }
    
    print("\n" + "=" * 50)
    print("📋 Summary:")
    print("=" * 50)
    
    required_ok = results['packages'] and results['env'] and results['imports']
    ml_ok = results['ml_data'] and results['ml_models']
    
    if required_ok:
        print("✅ Required components: READY")
    else:
        print("❌ Required components: NOT READY")
        if not results['packages']:
            print("   → Install: pip install -r requirements.txt")
        if not results['env']:
            print("   → Create .env file with GEMINI_API_KEY")
    
    if ml_ok:
        print("✅ ML components: READY")
    elif results['ml_data'] is None and results['ml_models'] is None:
        print("⚠️  ML components: OPTIONAL (not set up)")
        print("   → Run: python setup_ml.py")
    else:
        print("⚠️  ML components: PARTIAL")
        if not results['ml_data']:
            print("   → Run: python ml_data_generator.py")
        if not results['ml_models']:
            print("   → Run: python ml_models.py")
    
    if results['node_modules']:
        print("✅ React frontend: READY")
    else:
        print("⚠️  React frontend: OPTIONAL (not set up)")
        print("   → Run: npm install")
    
    print("\n" + "=" * 50)
    
    if required_ok:
        print("🎉 You can start the application!")
        print("\nStart backend:")
        print("  python main.py")
        print("\nStart React frontend (in another terminal):")
        print("  npm start")
    else:
        print("⚠️  Please fix the issues above before starting")
        sys.exit(1)

if __name__ == "__main__":
    main()

