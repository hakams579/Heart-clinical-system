import sys
import os

# Check if we can import required packages
def check_imports():
    missing = []
    try:
        import numpy
        print("✅ numpy available")
    except ImportError:
        missing.append("numpy")
        print("❌ numpy missing")
    
    try:
        import pandas
        print("✅ pandas available")
    except ImportError:
        missing.append("pandas")
        print("❌ pandas missing")
    
    try:
        import sklearn
        print("✅ scikit-learn available")
    except ImportError:
        missing.append("scikit-learn")
        print("❌ scikit-learn missing")
    
    return missing

def create_simple_model():
    """Create a simple model without complex dependencies"""
    
    missing = check_imports()
    if missing:
        print(f"Cannot proceed. Missing packages: {missing}")
        print("Please run: python check_python.py")
        return False
    
    import pandas as pd
    import numpy as np
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC
    import pickle
    
    # Check for dataset
    csv_file = "new heart clinical.csv"
    if not os.path.exists(csv_file):
        print(f"❌ Dataset file '{csv_file}' not found")
        print("Please place your CSV file in the same directory as this script")
        return False
    
    try:
        print("Loading dataset...")
        df = pd.read_csv(csv_file)
        print(f"✅ Dataset loaded: {len(df)} rows, {len(df.columns)} columns")
        
        # Prepare data
        print("Preparing data...")
        X = df.drop(columns=["DEATH_EVENT", "aspirin", "heparin"])
        y_aspirin = df["aspirin"]
        y_heparin = df["heparin"]
        
        # Split data
        X_train, X_test, y_aspirin_train, y_aspirin_test, y_heparin_train, y_heparin_test = train_test_split(
            X, y_aspirin, y_heparin, test_size=0.2, random_state=42
        )
        
        # Scale features
        print("Scaling features...")
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train models
        print("Training aspirin model...")
        aspirin_model = SVC(kernel='rbf', probability=True, random_state=42)
        aspirin_model.fit(X_train_scaled, y_aspirin_train)
        
        print("Training heparin model...")
        heparin_model = SVC(kernel='rbf', probability=True, random_state=42)
        heparin_model.fit(X_train_scaled, y_heparin_train)
        
        # Evaluate
        aspirin_score = aspirin_model.score(X_test_scaled, y_aspirin_test)
        heparin_score = heparin_model.score(X_test_scaled, y_heparin_test)
        
        print(f"✅ Aspirin model accuracy: {aspirin_score:.3f}")
        print(f"✅ Heparin model accuracy: {heparin_score:.3f}")
        
        # Save models
        print("Saving models...")
        os.makedirs('models', exist_ok=True)
        
        with open('models/scaler.pkl', 'wb') as f:
            pickle.dump(scaler, f)
        with open('models/aspirin_model.pkl', 'wb') as f:
            pickle.dump(aspirin_model, f)
        with open('models/heparin_model.pkl', 'wb') as f:
            pickle.dump(heparin_model, f)
        with open('models/features.pkl', 'wb') as f:
            pickle.dump(list(X.columns), f)
        
        print("✅ Models saved successfully!")
        
        # Test prediction
        print("Testing prediction...")
        sample = X_test.iloc[0:1]
        sample_scaled = scaler.transform(sample)
        
        aspirin_prob = aspirin_model.predict_proba(sample_scaled)[0][1]
        heparin_prob = heparin_model.predict_proba(sample_scaled)[0][1]
        
        print(f"Sample prediction - Aspirin: {aspirin_prob:.3f}, Heparin: {heparin_prob:.3f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during setup: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Heart Treatment System - Minimal Setup")
    print("=" * 50)
    
    if create_simple_model():
        print("\n🎉 Setup completed successfully!")
        print("You can now run the Flask app.")
    else:
        print("\n❌ Setup failed. Please check the errors above.")
