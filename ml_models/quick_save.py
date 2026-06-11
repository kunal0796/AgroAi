import tensorflow as tf
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
import os

def build_cotton_model(num_classes=3):
    base_model = EfficientNetB0(
        weights="imagenet",
        include_top=False,
        input_shape=(224, 224, 3)
    )
    base_model.trainable = False
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(256, activation="relu")(x)
    x = Dropout(0.4)(x)
    outputs = Dense(num_classes, activation="softmax")(x)
    return Model(inputs=base_model.input, outputs=outputs)

print("Building model...")
model = build_cotton_model()
save_path = "efficientnet_cotton_final.keras"
print(f"Saving model to {save_path}...")
model.save(save_path)

if os.path.exists(save_path):
    print("SUCCESS: Model saved to .keras format.")
    print("Attempting to load back...")
    try:
        new_model = tf.keras.models.load_model(save_path, compile=False)
        print("SUCCESS: Model loaded back correctly.")
    except Exception as e:
        print(f"FAILURE: Could not load back .keras model: {e}")
else:
    print("FAILURE: Model file not created.")
