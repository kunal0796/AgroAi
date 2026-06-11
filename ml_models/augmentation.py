# import tensorflow as tf
# from tensorflow.keras import layers

# AUTOTUNE = tf.data.AUTOTUNE

# # =====================================================
# # Base Augmentation (always applied)
# # =====================================================
# common_augmentation = tf.keras.Sequential([
#     layers.RandomFlip("horizontal"),
#     layers.RandomRotation(0.1),
#     layers.RandomZoom(0.1),
# ])


# # =====================================================
# # BLUR via depthwise convolution (RANK-SAFE)
# # =====================================================
# def blur(image):
#     # 3x3 averaging kernel
#     kernel = tf.ones((3, 3, 3, 1), dtype=tf.float32) / 9.0
#     kernel = tf.repeat(kernel, repeats=1, axis=3)

#     image = tf.expand_dims(image, axis=0)  # (1,H,W,C)
#     image = tf.nn.depthwise_conv2d(
#         image,
#         kernel,
#         strides=[1, 1, 1, 1],
#         padding="SAME"
#     )
#     image = tf.squeeze(image, axis=0)  # (H,W,C)
#     return image


# # =====================================================
# # Quality-Robustness Augmentation
# # =====================================================
# def quality_augmentation(image):
#     image = tf.cast(image, tf.float32)

#     image = tf.cond(
#         tf.random.uniform([]) < 0.065,
#         lambda: blur(image),
#         lambda: image
#     )

#     image = tf.cond(
#         tf.random.uniform([]) < 0.049,
#         lambda: tf.image.adjust_brightness(image, -0.15),
#         lambda: image
#     )

#     image = tf.cond(
#         tf.random.uniform([]) < 0.1207,
#         lambda: tf.image.adjust_contrast(image, 0.6),
#         lambda: image
#     )

#     return image


# # =====================================================
# # Class-Aware Augmentation (EXACT multipliers)
# #
# # 0 → ballworm → 1.8
# # 1 → healthy  → 1.3
# # 2 → Whitefly → 1.0
# # =====================================================
# def class_aware_augmentation(image, label):

#     image = common_augmentation(image)

#     # Always apply once
#     image = quality_augmentation(image)

#     # Extra probability
#     extra_prob = tf.where(
#         tf.equal(label, 0),  # ballworm
#         0.8,
#         tf.where(
#             tf.equal(label, 1),  # healthy
#             0.3,
#             0.0
#         )
#     )

#     image = tf.cond(
#         tf.random.uniform([]) < extra_prob,
#         lambda: quality_augmentation(image),
#         lambda: image
#     )

#     return image, label


# # =====================================================
# # Dataset integration (PER-IMAGE SAFE)
# # =====================================================
# def apply_augmentation(train_ds, batch_size):
#     train_ds = train_ds.unbatch()
#     train_ds = train_ds.map(
#         class_aware_augmentation,
#         num_parallel_calls=AUTOTUNE
#     )
#     train_ds = train_ds.batch(batch_size)
#     train_ds = train_ds.prefetch(AUTOTUNE)
#     return train_ds


import tensorflow as tf
from tensorflow.keras import layers

AUTOTUNE = tf.data.AUTOTUNE

# =====================================================
# Base geometric augmentations
# =====================================================

common_augmentation = tf.keras.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.1),
    layers.RandomZoom(0.1)
])


# =====================================================
# Blur function (CPU safe)
# =====================================================

def blur(image):

    image = tf.expand_dims(image, 0)

    image = tf.nn.avg_pool2d(
        image,
        ksize=3,
        strides=1,
        padding="SAME"
    )

    image = tf.squeeze(image, 0)

    return image


# =====================================================
# Quality augmentation based on profiling
# =====================================================

def quality_augmentation(image):
    image = tf.cast(image, tf.float32)
    
    # Random blur
    image = tf.cond(
        tf.random.uniform([]) < 0.10,
        lambda: blur(image),
        lambda: image
    )
    
    # Random brightness tuning
    image = tf.cond(
        tf.random.uniform([]) < 0.05,
        lambda: tf.image.adjust_brightness(image, -0.15),
        lambda: image
    )
    
    # Random contrast tuning
    image = tf.cond(
        tf.random.uniform([]) < 0.08,
        lambda: tf.image.adjust_contrast(image, 0.6),
        lambda: image
    )
    
    return image



# =====================================================
# Class aware augmentation
#
# class order expected:
# 0 -> Healthy
# 1 -> Mosaic
# 2 -> RedRot
# =====================================================

def class_aware_augmentation(image, label, crop="cotton"):
    image = common_augmentation(image)

    if crop == "cotton":
        # Cotton labeling: 0:Whitefly, 1:ballworm, 2:healthy
        extra_prob = tf.where(
            tf.equal(label, 0), 0.40,   # Whitefly
            tf.where(
                tf.equal(label, 1), 0.40,   # ballworm
                0.15                        # healthy
            )
        )
    else:
        # Sugarcane labeling: 0:Healthy, 1:Mosaic, 2:RedRot
        extra_prob = tf.where(
            tf.equal(label, 0), 0.15,   # Healthy
            tf.where(
                tf.equal(label, 1), 0.40,   # Mosaic
                0.40                        # RedRot
            )
        )

    image = tf.cond(
        tf.random.uniform([]) < extra_prob,
        lambda: quality_augmentation(image),
        lambda: image
    )

    return image, label




# =====================================================
# Dataset integration
# =====================================================

def apply_augmentation(train_ds, batch_size, crop="cotton"):

    train_ds = train_ds.unbatch()

    train_ds = train_ds.map(
        lambda x, y: class_aware_augmentation(x, y, crop=crop),
        num_parallel_calls=AUTOTUNE
    )

    train_ds = train_ds.batch(batch_size)

    train_ds = train_ds.prefetch(AUTOTUNE)

    return train_ds