import keras
import os
import sys
import numpy as np
import cv2

model_path = os.path.join(os.path.dirname(__file__), "sugarcane_model.keras")

print(f"Loading {model_path} with STANDALONE KERAS...")
try:
    model = keras.models.load_model(model_path, compile=False)
    print("SUCCESS!")
    
    # Test a dummy prediction
    dummy_input = np.zeros((1, 224, 224, 3))
    preds = model.predict(dummy_input, verbose=0)
    print(f"Dummy Prediction: {preds}")
    
except Exception as e:
    print(f"\n--- STANDALONE LOAD ERROR ---")
    import traceback
    traceback.print_exc()
    sys.exit(1)
