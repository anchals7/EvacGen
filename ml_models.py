"""
ML Models for EvacGen MVP
KMeans clustering for users and RandomForest for action prioritization.
"""

import pandas as pd
import numpy as np
import os
import pickle
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')


class UserClusterModel:
    """KMeans-based user clustering model."""
    
    def __init__(self, n_clusters=3, random_state=42):
        self.n_clusters = n_clusters
        self.random_state = random_state
        self.kmeans = None
        self.scaler = StandardScaler()
        self.feature_names = ["preparedness_score", "risk_tolerance", "mobility_score"]
        self.cluster_descriptions = {
            0: "Low Preparedness - High Risk Tolerance",
            1: "Moderate Preparedness - Balanced Profile",
            2: "High Preparedness - Low Risk Tolerance"
        }
    
    def train(self, users_df):
        """
        Train KMeans model on user data.
        
        Args:
            users_df: DataFrame with user features
        """
        X = users_df[self.feature_names].values
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Train KMeans
        self.kmeans = KMeans(n_clusters=self.n_clusters, random_state=self.random_state, n_init=10)
        self.kmeans.fit(X_scaled)
        
        return self
    
    def predict_cluster(self, user_features):
        """
        Predict cluster for a new user.
        
        Args:
            user_features: Dict with preparedness_score, risk_tolerance, mobility_score
        
        Returns:
            Cluster ID (0, 1, or 2) and description
        """
        if self.kmeans is None:
            raise ValueError("Model not trained. Call train() first.")
        
        # Convert to array
        features = np.array([
            user_features.get("preparedness_score", 0.5),
            user_features.get("risk_tolerance", 0.5),
            user_features.get("mobility_score", 0.5)
        ]).reshape(1, -1)
        
        # Scale
        features_scaled = self.scaler.transform(features)
        
        # Predict
        cluster_id = self.kmeans.predict(features_scaled)[0]
        
        return {
            "cluster_id": int(cluster_id),
            "cluster_label": f"Cluster {cluster_id + 1}",
            "description": self.cluster_descriptions.get(cluster_id, "Unknown Cluster")
        }
    
    def save(self, filepath):
        """Save model to file."""
        model_data = {
            "kmeans": self.kmeans,
            "scaler": self.scaler,
            "n_clusters": self.n_clusters,
            "feature_names": self.feature_names,
            "cluster_descriptions": self.cluster_descriptions
        }
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load(self, filepath):
        """Load model from file."""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        self.kmeans = model_data["kmeans"]
        self.scaler = model_data["scaler"]
        self.n_clusters = model_data["n_clusters"]
        self.feature_names = model_data["feature_names"]
        self.cluster_descriptions = model_data["cluster_descriptions"]


class ActionPrioritizationModel:
    """RandomForest-based action prioritization model."""
    
    def __init__(self, n_estimators=100, random_state=42):
        self.n_estimators = n_estimators
        self.random_state = random_state
        self.model = None
        self.feature_columns = None
        self.action_labels = ["a1", "a2", "a3", "a4", "a5"]
        self.action_names = [
            "Monitor alerts and stay informed",
            "Secure your location and prepare",
            "Gather emergency supplies",
            "Review evacuation routes",
            "Follow protective actions"
        ]
    
    def train(self, hazard_action_df):
        """
        Train RandomForest model on hazard-action data.
        
        Args:
            hazard_action_df: DataFrame with hazard, severity, user_context, risk, and action scores
        """
        # Prepare features
        X = pd.get_dummies(hazard_action_df[["hazard", "severity", "user_context"]])
        self.feature_columns = X.columns.tolist()
        
        # Prepare targets (action priority scores)
        y = hazard_action_df[self.action_labels].values
        
        # Train model
        self.model = RandomForestRegressor(
            n_estimators=self.n_estimators,
            random_state=self.random_state,
            max_depth=10,
            min_samples_split=5
        )
        self.model.fit(X, y)
        
        return self
    
    def predict_priorities(self, hazard, severity, user_context):
        """
        Predict action priority scores for given inputs.
        
        Args:
            hazard: Hazard type
            severity: Severity level (low, medium, high)
            user_context: User context (apartment, house, mobile_home)
        
        Returns:
            Dictionary with action priorities and risk score
        """
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        
        # Create input DataFrame
        input_df = pd.DataFrame([{
            "hazard": hazard,
            "severity": severity,
            "user_context": user_context
        }])
        
        # One-hot encode
        X_input = pd.get_dummies(input_df)
        
        # Align columns with training data
        X_input = X_input.reindex(columns=self.feature_columns, fill_value=0)
        
        # Predict
        action_scores = self.model.predict(X_input)[0]
        
        # Calculate risk score (average of action scores, weighted by severity)
        severity_weights = {"low": 0.3, "medium": 0.6, "high": 0.9}
        base_risk = np.mean(action_scores)
        risk_score = base_risk * severity_weights.get(severity.lower(), 0.6)
        risk_score = np.clip(risk_score, 0, 1)
        
        # Create ranked actions
        action_priorities = []
        for i, (label, name, score) in enumerate(zip(self.action_labels, self.action_names, action_scores)):
            action_priorities.append({
                "action_id": label,
                "action_name": name,
                "priority_score": float(score),
                "rank": i + 1
            })
        
        # Sort by priority score (descending)
        action_priorities.sort(key=lambda x: x["priority_score"], reverse=True)
        
        # Update ranks
        for i, action in enumerate(action_priorities):
            action["rank"] = i + 1
        
        return {
            "risk_score": float(risk_score),
            "actions": action_priorities
        }
    
    def save(self, filepath):
        """Save model to file."""
        model_data = {
            "model": self.model,
            "feature_columns": self.feature_columns,
            "action_labels": self.action_labels,
            "action_names": self.action_names
        }
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load(self, filepath):
        """Load model from file."""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        self.model = model_data["model"]
        self.feature_columns = model_data["feature_columns"]
        self.action_labels = model_data["action_labels"]
        self.action_names = model_data["action_names"]


def train_models(data_dir="ml_data", models_dir="ml_models"):
    """
    Train and save both ML models.
    
    Args:
        data_dir: Directory containing training data
        models_dir: Directory to save trained models
    """
    print("🔄 Training ML models...")
    
    # Load data
    users_path = os.path.join(data_dir, "users.csv")
    hazard_action_path = os.path.join(data_dir, "hazard_actions.csv")
    
    if not os.path.exists(users_path) or not os.path.exists(hazard_action_path):
        raise FileNotFoundError(
            f"Training data not found. Please run ml_data_generator.py first.\n"
            f"Expected: {users_path}, {hazard_action_path}"
        )
    
    users_df = pd.read_csv(users_path)
    hazard_action_df = pd.read_csv(hazard_action_path)
    
    # Train user clustering model
    print("📊 Training user clustering model (KMeans)...")
    cluster_model = UserClusterModel()
    cluster_model.train(users_df)
    
    # Train action prioritization model
    print("🎯 Training action prioritization model (RandomForest)...")
    priority_model = ActionPrioritizationModel()
    priority_model.train(hazard_action_df)
    
    # Save models
    Path(models_dir).mkdir(exist_ok=True)
    cluster_path = os.path.join(models_dir, "user_cluster_model.pkl")
    priority_path = os.path.join(models_dir, "action_priority_model.pkl")
    
    cluster_model.save(cluster_path)
    priority_model.save(priority_path)
    
    print(f"✅ Saved cluster model to {cluster_path}")
    print(f"✅ Saved priority model to {priority_path}")
    
    return cluster_model, priority_model


def load_models(models_dir="ml_models"):
    """
    Load trained models from disk.
    
    Args:
        models_dir: Directory containing saved models
    
    Returns:
        Tuple of (cluster_model, priority_model)
    """
    cluster_path = os.path.join(models_dir, "user_cluster_model.pkl")
    priority_path = os.path.join(models_dir, "action_priority_model.pkl")
    
    if not os.path.exists(cluster_path) or not os.path.exists(priority_path):
        raise FileNotFoundError(
            f"Models not found. Please run train_models() first.\n"
            f"Expected: {cluster_path}, {priority_path}"
        )
    
    cluster_model = UserClusterModel()
    cluster_model.load(cluster_path)
    
    priority_model = ActionPrioritizationModel()
    priority_model.load(priority_path)
    
    return cluster_model, priority_model


if __name__ == "__main__":
    # Generate data and train models
    from ml_data_generator import main as generate_data
    
    print("Step 1: Generating data...")
    generate_data()
    
    print("\nStep 2: Training models...")
    train_models()
    
    print("\n✅ ML models ready!")

