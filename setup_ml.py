"""
Quick setup script for ML models.
Run this to generate data and train models in one step.
"""

import os
import sys

def main():
    print("🚀 EvacGen ML Setup")
    print("=" * 50)
    
    # Step 1: Generate data
    print("\n📊 Step 1: Generating synthetic training data...")
    try:
        from ml_data_generator import main as generate_data
        generate_data()
        print("✅ Data generation complete!")
    except Exception as e:
        print(f"❌ Error generating data: {e}")
        sys.exit(1)
    
    # Step 2: Train models
    print("\n🤖 Step 2: Training ML models...")
    try:
        from ml_models import train_models
        train_models()
        print("✅ Model training complete!")
    except Exception as e:
        print(f"❌ Error training models: {e}")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("✅ ML setup complete!")
    print("\nYou can now:")
    print("  1. Start the backend: python main.py")
    print("  2. Start React frontend: npm start")
    print("  3. Use ML features in the API!")

if __name__ == "__main__":
    main()

