import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
import tensorflow as tf
import numpy as np

model_path = "ml_models/sugarcane_model.keras"

print("--- TESTING LOADING ---")
try:
    import keras
    print("Trying with pure keras...")
    model = keras.models.load_model(model_path, compile=False)
    print("SUCCESS: Loaded with pure keras")
    print("Input shape:", model.input_shape)
except Exception as e:
    print("FAILED with pure keras:", str(e))

try:
    print("\nTrying with tf.keras...")
    model = tf.keras.models.load_model(model_path, compile=False)
    print("SUCCESS: Loaded with tf.keras")
    print("Input shape:", model.input_shape)
except Exception as e:
    print("FAILED with tf.keras:", str(e))
