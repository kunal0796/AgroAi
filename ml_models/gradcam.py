# import tensorflow as tf
# import numpy as np
# import cv2
# import matplotlib.pyplot as plt
# from tkinter import Tk, filedialog

# # ----------------------------
# # CONFIG
# # ----------------------------
# IMG_SIZE = (224, 224)
# CLASS_NAMES = ['Whitefly', 'ballworm', 'healthy']
# LAST_CONV_LAYER = "top_conv"

# # ----------------------------
# # Load trained model
# # ----------------------------
# model = tf.keras.models.load_model("efficientnet_cotton_final")

# # ----------------------------
# # File picker
# # ----------------------------
# def pick_image():
#     root = Tk()
#     root.withdraw()
#     file_path = filedialog.askopenfilename(
#         title="Select Leaf Image",
#         filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
#     )
#     return file_path

# # ----------------------------
# # Load & preprocess image (MATCH TRAINING)
# # ----------------------------
# def load_image(img_path):
#     img = cv2.imread(img_path)
#     if img is None:
#         raise ValueError("❌ Failed to load image")

#     img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#     img = cv2.resize(img, IMG_SIZE)
#     img = img.astype(np.float32)   # ✅ NO SCALING
#     return img

# # ----------------------------
# # Grad-CAM generation
# # ----------------------------
# def generate_gradcam(img_array, model, class_index):
#     grad_model = tf.keras.models.Model(
#         inputs=model.inputs,
#         outputs=[
#             model.get_layer(LAST_CONV_LAYER).output,
#             model.output
#         ]
#     )

#     with tf.GradientTape() as tape:
#         conv_outputs, predictions = grad_model(
#             tf.expand_dims(img_array, axis=0)
#         )
#         loss = predictions[:, class_index]

#     grads = tape.gradient(loss, conv_outputs)
#     pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
#     conv_outputs = conv_outputs[0]

#     heatmap = tf.reduce_sum(conv_outputs * pooled_grads, axis=-1)

#     heatmap = np.maximum(heatmap, 0)
#     heatmap /= (np.max(heatmap) + 1e-8)

#     return heatmap

# # ----------------------------
# # Overlay heatmap
# # ----------------------------
# def overlay_heatmap(img, heatmap, alpha=0.4):
#     heatmap = cv2.resize(heatmap, IMG_SIZE)
#     heatmap = np.uint8(255 * heatmap)
#     heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

#     img_uint8 = np.uint8(img)   # already 0–255
#     return cv2.addWeighted(heatmap, alpha, img_uint8, 1 - alpha, 0)

# # ----------------------------
# # Prediction + Grad-CAM
# # ----------------------------
# def predict_with_gradcam():
#     image_path = pick_image()
#     if not image_path:
#         print("❌ No image selected")
#         return

#     img = load_image(image_path)

#     preds = model.predict(np.expand_dims(img, axis=0), verbose=0)
#     class_index = np.argmax(preds)
#     confidence = preds[0][class_index]

#     heatmap = generate_gradcam(img, model, class_index)
#     cam_image = overlay_heatmap(img, heatmap)

#     print(f"\nPrediction : {CLASS_NAMES[class_index]}")
#     print(f"Confidence : {confidence * 100:.2f}%")

#     plt.figure(figsize=(10, 4))

#     plt.subplot(1, 2, 1)
#     plt.title("Original Image")
#     plt.imshow(img.astype(np.uint8))
#     plt.axis("off")

#     plt.subplot(1, 2, 2)
#     plt.title("Grad-CAM")
#     plt.imshow(cam_image)
#     plt.axis("off")

#     plt.tight_layout()
#     plt.show()

# # ----------------------------
# # RUN
# # ----------------------------
# if __name__ == "__main__":
#     predict_with_gradcam()


import tensorflow as tf
import numpy as np
import cv2
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog
from classsnames import CLASS_NAMES

MODEL_PATH = "sugarcane_model.keras"
IMG_SIZE = (224,224)

# Load model
model = tf.keras.models.load_model(MODEL_PATH)

# Last conv layer of EfficientNetB0
LAST_CONV_LAYER = "top_conv"


# ----------------------------
# Select image from system
# ----------------------------
def choose_image():
    root = Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        title="Select leaf image",
        filetypes=[("Image files","*.jpg *.jpeg *.png")]
    )

    return file_path


# ----------------------------
# Load and preprocess image
# ----------------------------
def load_image(path):

    img = cv2.imread(path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    img = cv2.resize(img, IMG_SIZE)

    img = img.astype("float32")   # IMPORTANT (same as training)

    return img


# ----------------------------
# Generate GradCAM heatmap
# ----------------------------
def make_gradcam_heatmap(img_array, model, class_index):

    grad_model = tf.keras.models.Model(
        inputs=model.inputs,
        outputs=[
            model.get_layer(LAST_CONV_LAYER).output,
            model.output
        ]
    )

    with tf.GradientTape() as tape:

        conv_outputs, predictions = grad_model(
            tf.expand_dims(img_array,0)
        )

        loss = predictions[:, class_index]

    grads = tape.gradient(loss, conv_outputs)

    pooled_grads = tf.reduce_mean(grads, axis=(0,1,2))

    conv_outputs = conv_outputs[0]

    heatmap = tf.reduce_sum(conv_outputs * pooled_grads, axis=-1)

    heatmap = np.maximum(heatmap,0)

    heatmap /= np.max(heatmap) + 1e-8

    return heatmap


# ----------------------------
# Overlay heatmap
# ----------------------------
def overlay_heatmap(img, heatmap, alpha=0.4):

    heatmap = cv2.resize(heatmap, IMG_SIZE)

    heatmap = np.uint8(255 * heatmap)

    heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

    img = np.uint8(img)

    result = cv2.addWeighted(
        heatmap,
        alpha,
        img,
        1-alpha,
        0
    )

    return result


# ----------------------------
# Predict + visualize
# ----------------------------
def run_gradcam():

    path = choose_image()

    if not path:
        print("No image selected")
        return

    img = load_image(path)

    preds = model.predict(np.expand_dims(img,0), verbose=0)

    class_index = np.argmax(preds)

    confidence = preds[0][class_index]

    heatmap = make_gradcam_heatmap(img, model, class_index)

    cam = overlay_heatmap(img, heatmap)

    print("\nPrediction:", CLASS_NAMES[class_index])
    print("Confidence:", round(confidence*100,2),"%")

    plt.figure(figsize=(10,4))

    plt.subplot(1,2,1)
    plt.title("Original Image")
    plt.imshow(img.astype("uint8"))
    plt.axis("off")

    plt.subplot(1,2,2)
    plt.title("GradCAM")
    plt.imshow(cam)
    plt.axis("off")

    plt.show()


# ----------------------------
# Run
# ----------------------------
if __name__ == "__main__":
    run_gradcam()