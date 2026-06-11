import tensorflow as tf
import os
import sys

model_path = os.path.join(os.path.dirname(__file__), "sugarcane_model.keras")

print(f"Checking model at: {model_path}")
print(f"File exists: {os.path.exists(model_path)}")
if os.path.exists(model_path):
    print(f"File size: {os.path.getsize(model_path)} bytes")

try:
    print("Attempting to load model with tf.keras.models.load_model...")
    model = tf.keras.models.load_model(model_path, compile=False)
    print("Successfully loaded!")
    print(f"Model input shape: {model.input_shape}")
except Exception as e:
    print("\n--- LOAD ERROR ---")
    import traceback
    traceback.print_exc()
    sys.exit(1)
