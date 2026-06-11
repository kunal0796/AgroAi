import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"  # CPU only for stability
import tensorflow as tf
import numpy as np
import cv2
import sys
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model

# ----------------------------
# Get args from Node
# ----------------------------
crop = sys.argv[1]
img_path = sys.argv[2]

# ----------------------------
# Model paths + class names
# ----------------------------
if crop == "cotton":
    # Modern .keras format for Keras 3
    final_path = os.path.join(os.path.dirname(__file__), "efficientnet_cotton_final.keras")
    best_path = os.path.join(os.path.dirname(__file__), "efficientnet_cotton_best.keras")
    # Fallbacks for legacy/WIP training
    folder_path = os.path.join(os.path.dirname(__file__), "efficientnet_cotton_final")
    CLASS_NAMES = ["Whitefly", "ballworm", "healthy"]


elif crop == "sugarcane":
    model_path = os.path.join(os.path.dirname(__file__), "sugarcane_model.keras")
    CLASS_NAMES = ["Healthy", "Mosaic", "RedRot"]
else:
    print("Unknown crop")
    sys.exit(1)

# ----------------------------
# Build cotton model (if needed)
# ----------------------------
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

# ----------------------------
# Load model
# ----------------------------
try:
    if crop == "cotton":
        if os.path.exists(final_path):
            model = tf.keras.models.load_model(final_path, compile=False)
        elif os.path.exists(best_path):
            model = tf.keras.models.load_model(best_path, compile=False)
        elif os.path.exists(folder_path):
            # Try loading SavedModel folder as fallback
            model = tf.keras.models.load_model(folder_path, compile=False)
        else:
            raise FileNotFoundError("No cotton model found (.keras or SavedModel).")

    else:
        # Sugarcane logic
        if os.path.exists(model_path):
             model = tf.keras.models.load_model(model_path, compile=False)
        else:
             raise FileNotFoundError(f"Sugarcane model not found at {model_path}")
except Exception as e:
    print(f"Error loading model: {str(e)}")
    sys.exit(1)


# ----------------------------
# Predict
# ----------------------------
try:
    img = cv2.imread(img_path)
    if img is None:
        print("Image not found")
        sys.exit(1)

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (224, 224))
    img = img.astype("float32")
    # Note: No /255.0 here because EfficientNetB0 has internal Rescaling(1./255)

    img = np.expand_dims(img, 0)

    preds = model.predict(img, verbose=0)
    class_index = np.argmax(preds)
    confidence = preds[0][class_index]

    print(f"{CLASS_NAMES[class_index]} ({confidence*100:.2f}%)", end="")
except Exception as e:
    print(f"Error predicting: {str(e)}")
    sys.exit(1)