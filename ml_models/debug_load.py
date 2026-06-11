import tensorflow as tf
import os
import sys

path = "efficientnet_cotton_final"
try:
    print(f"Attempting to load model from {path} using tf.saved_model.load")
    model = tf.saved_model.load(path)
    print("Raw SavedModel loaded successfully!")
    print(list(model.signatures.keys()))
except Exception as e:
    print(f"tf.saved_model.load failed: {e}")

