"""
ML Data Generator for EvacGen MVP
Generates synthetic user and hazard-action data for ML model training.
"""

import pandas as pd
import numpy as np
import os
import json
from pathlib import Path


def generate_user_data(n_users=150, random_state=42):
    """
    Generate synthetic user data for clustering.
    
    Args:
        n_users: Number of users to generate
        random_state: Random seed for reproducibility
    
    Returns:
        DataFrame with user features
    """
    np.random.seed(random_state)
    
    users = pd.DataFrame({
        "preparedness_score": np.random.beta(2, 3, n_users),  # Skewed toward lower preparedness
        "risk_tolerance": np.random.beta(3, 2, n_users),      # Skewed toward higher risk tolerance
        "mobility_score": np.random.beta(2.5, 2.5, n_users)  # Balanced distribution
    })
    
    # Round to 2 decimal places
    users = users.round(2)
    
    return users


def generate_hazard_action_data(n_samples_per_combination=50, random_state=42):
    """
    Generate synthetic hazard-action priority data.
    
    Args:
        n_samples_per_combination: Number of samples per hazard-severity combination
        random_state: Random seed for reproducibility
    
    Returns:
        DataFrame with hazard, severity, user_context, risk, and action priority scores
    """
    np.random.seed(random_state)
    
    hazards = ["earthquake", "flood", "wildfire", "hurricane", "tornado", 
               "winter_storm", "extreme_heat", "landslide", "tsunami", 
               "pandemic", "power_outage", "chemical_spill", "volcano", 
               "drought", "thunderstorm"]
    
    severity_levels = ["low", "medium", "high"]
    user_contexts = ["apartment", "house", "mobile_home"]
    
    # Action labels (5 core actions)
    action_labels = ["a1", "a2", "a3", "a4", "a5"]
    
    rows = []
    
    for hazard in hazards:
        for severity in severity_levels:
            for _ in range(n_samples_per_combination):
                user_context = np.random.choice(user_contexts)
                
                # Risk score based on severity (higher severity = higher base risk)
                severity_multiplier = {"low": 0.3, "medium": 0.6, "high": 0.9}[severity]
                risk = np.clip(np.random.beta(2, 2) * severity_multiplier + 
                              np.random.normal(0, 0.1), 0, 1)
                
                # Action priority scores (sum to ~1, with some variation)
                action_scores = np.random.dirichlet([2, 3, 2.5, 2, 1.5])
                # Add some hazard-specific bias
                if hazard in ["earthquake", "tornado"]:
                    action_scores[0] *= 1.3  # First action more important
                elif hazard in ["flood", "hurricane"]:
                    action_scores[1] *= 1.2  # Second action more important
                
                # Normalize
                action_scores = action_scores / action_scores.sum()
                
                row = [hazard, severity, user_context, round(risk, 3)]
                row.extend([round(score, 3) for score in action_scores])
                rows.append(row)
    
    columns = ["hazard", "severity", "user_context", "risk"] + action_labels
    df = pd.DataFrame(rows, columns=columns)
    
    return df


def save_data(users_df, hazard_action_df, data_dir="ml_data"):
    """
    Save generated data to CSV files.
    
    Args:
        users_df: User data DataFrame
        hazard_action_df: Hazard-action data DataFrame
        data_dir: Directory to save data files
    """
    Path(data_dir).mkdir(exist_ok=True)
    
    users_path = os.path.join(data_dir, "users.csv")
    hazard_action_path = os.path.join(data_dir, "hazard_actions.csv")
    
    users_df.to_csv(users_path, index=False)
    hazard_action_df.to_csv(hazard_action_path, index=False)
    
    print(f"✅ Saved user data to {users_path} ({len(users_df)} users)")
    print(f"✅ Saved hazard-action data to {hazard_action_path} ({len(hazard_action_df)} samples)")
    
    return users_path, hazard_action_path


def main():
    """Generate and save all ML training data."""
    print("🔄 Generating synthetic ML training data...")
    
    # Generate user data
    users_df = generate_user_data(n_users=150)
    
    # Generate hazard-action data
    hazard_action_df = generate_hazard_action_data(n_samples_per_combination=50)
    
    # Save data
    save_data(users_df, hazard_action_df)
    
    print("\n📊 Data Summary:")
    print(f"Users: {len(users_df)}")
    print(f"Hazard-Action Samples: {len(hazard_action_df)}")
    print(f"\nUser Data Stats:")
    print(users_df.describe())
    print(f"\nHazard-Action Data Sample:")
    print(hazard_action_df.head())


if __name__ == "__main__":
    main()

