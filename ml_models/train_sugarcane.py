import os
# os.environ["CUDA_VISIBLE_DEVICES"] = "-1"   # GPU training enabled

import tensorflow as tf
from tensorflow.keras import layers
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

from augmentation import apply_augmentation
from classsnames import CLASS_NAMES


# =============================
# CONFIG
# =============================

DATASET_PATH = "dataset/sugarcane"

IMG_SIZE = (224,224)
BATCH_SIZE = 32

EPOCHS_STAGE1 = 15
EPOCHS_STAGE2 = 10



AUTOTUNE = tf.data.AUTOTUNE


# =============================
# LOAD DATASETS
# =============================

train_ds = tf.keras.utils.image_dataset_from_directory(
    f"{DATASET_PATH}/train",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    f"{DATASET_PATH}/val",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

test_ds = tf.keras.utils.image_dataset_from_directory(
    f"{DATASET_PATH}/test",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)


# =============================
# AUGMENTATION
# =============================

train_ds = apply_augmentation(train_ds, BATCH_SIZE, crop="sugarcane")


val_ds = val_ds.prefetch(AUTOTUNE)
test_ds = test_ds.prefetch(AUTOTUNE)


# =============================
# MODEL
# =============================

base_model = EfficientNetB0(
    include_top=False,
    weights="imagenet",
    input_shape=(224,224,3)
)

base_model.trainable = False


x = base_model.output

x = layers.GlobalAveragePooling2D()(x)

x = layers.BatchNormalization()(x)

x = layers.Dense(256, activation="relu")(x)

x = layers.Dropout(0.4)(x)

outputs = layers.Dense(len(CLASS_NAMES), activation="softmax")(x)

model = Model(base_model.input, outputs)


# =============================
# COMPILE
# =============================

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=3e-4),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()


# =============================
# CALLBACKS
# =============================

early_stop = EarlyStopping(
    monitor="val_loss",
    patience=5,
    restore_best_weights=True
)

checkpoint = ModelCheckpoint(
    "sugarcane_model.keras",
    monitor="val_accuracy",
    save_best_only=True
)


# =============================
# STAGE 1 TRAINING
# =============================

print("\nStage 1: Training classification head\n")

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS_STAGE1,
    callbacks=[early_stop, checkpoint]
)


# =============================
# STAGE 2 FINE TUNING
# =============================

print("\nStage 2: Fine tuning EfficientNet\n")

base_model.trainable = True

for layer in base_model.layers[:-40]:
    layer.trainable = False


model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)


history_fine = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS_STAGE2,
    callbacks=[early_stop, checkpoint]
)



# =============================
# TEST EVALUATION
# =============================

test_loss, test_acc = model.evaluate(test_ds)

print("\nFinal Test Accuracy:", test_acc)