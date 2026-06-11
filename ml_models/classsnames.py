# import tensorflow as tf

# train_ds = tf.keras.utils.image_dataset_from_directory(
#     "dataset/cotton/train",
#     image_size=(224, 224),
#     batch_size=32
# )

# print(train_ds.class_names)

# import tensorflow as tf

# train_ds = tf.keras.utils.image_dataset_from_directory(
#     "dataset/sugarcane/train",
#     image_size=(224, 224),
#     batch_size=32
# )

# print("\nDetected class order:")
# print(train_ds.class_names)

CLASS_NAMES = [
    "Healthy",
    "Mosaic",
    "RedRot"
]