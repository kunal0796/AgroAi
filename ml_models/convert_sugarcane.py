import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
import tensorflow as tf
import keras

try:
    print("Attempting to load .keras model...")
    # Try pure keras first
    model = keras.models.load_model("ml_models/sugarcane_model.keras", compile=False)
    print("Model loaded with keras. Saving as SavedModel...")
    model.export("ml_models/sugarcane_saved_model")
    print("Success! Saved to ml_models/sugarcane_saved_model")
except Exception as e:
    print(f"Keras export failed: {e}")
    try:
        print("Attempting with tf.keras...")
        model = tf.keras.models.load_model("ml_models/sugarcane_model.keras", compile=False)
        model.save("ml_models/sugarcane_saved_model", save_format="tf")
        print("Success! Saved to ml_models/sugarcane_saved_model (tf)")
    except Exception as e2:
        print(f"TF export failed: {e2}")
