# import cv2
# import numpy as np
# import os
# import matplotlib.pyplot as plt
# from tqdm import tqdm

# # -----------------------------
# # Image Quality Metrics
# # -----------------------------
# def compute_metrics(image_path):
#     img = cv2.imread(image_path)
#     if img is None:
#         return None

#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#     blur = cv2.Laplacian(gray, cv2.CV_64F).var()
#     brightness = np.mean(gray)
#     contrast = np.std(gray)

#     return blur, brightness, contrast


# # -----------------------------
# # Profile One Dataset Split
# # -----------------------------
# def profile_split(split_path):
#     blur_vals, bright_vals, contrast_vals = [], [], []

#     for root, _, files in os.walk(split_path):
#         for file in tqdm(files, desc=f"Processing {split_path}"):
#             if file.lower().endswith((".jpg", ".jpeg", ".png")):
#                 metrics = compute_metrics(os.path.join(root, file))
#                 if metrics:
#                     blur, bright, contrast = metrics
#                     blur_vals.append(blur)
#                     bright_vals.append(bright)
#                     contrast_vals.append(contrast)

#     return np.array(blur_vals), np.array(bright_vals), np.array(contrast_vals)


# # -----------------------------
# # Plot Histograms
# # -----------------------------
# def plot_hist(data, title, xlabel):
#     plt.figure()
#     plt.hist(data, bins=40)
#     plt.title(title)
#     plt.xlabel(xlabel)
#     plt.ylabel("Count")
#     plt.show()


# # -----------------------------
# # Summary Statistics
# # -----------------------------
# def summarize(name, arr):
#     return {
#         "Split": name,
#         "Mean": round(np.mean(arr), 2),
#         "Std": round(np.std(arr), 2),
#         "Min": round(np.min(arr), 2),
#         "Max": round(np.max(arr), 2)
#     }


# # -----------------------------
# # MAIN
# # -----------------------------
# if __name__ == "__main__":
#     BASE_PATH = "dataset/cotton"

#     splits = ["train", "val", "test"]
#     results = {}

#     for split in splits:
#         path = os.path.join(BASE_PATH, split)
#         blur, bright, contrast = profile_split(path)

#         results[split] = {
#             "blur": blur,
#             "brightness": bright,
#             "contrast": contrast
#         }

#         print(summarize(f"{split.upper()} Blur", blur))
#         print(summarize(f"{split.upper()} Brightness", bright))
#         print(summarize(f"{split.upper()} Contrast", contrast))
#         print("-" * 50)

#     # Plot distributions
#     for split in splits:
#         plot_hist(results[split]["blur"], f"{split.upper()} Blur Distribution", "Blur Score")
#         plot_hist(results[split]["brightness"], f"{split.upper()} Brightness Distribution", "Brightness")
#         plot_hist(results[split]["contrast"], f"{split.upper()} Contrast Distribution", "Contrast")
# low_light_pct = (results["train"]["brightness"] < 80).mean() * 100
# print(f"Low-light images in TRAIN: {low_light_pct:.2f}%")
# low_contrast_pct = (results["train"]["contrast"] < 30).mean() * 100
# print(f"Low-contrast images in TRAIN: {low_contrast_pct:.2f}%")
# threshold = 100
# blur_pct = (results["train"]["blur"] < threshold).mean() * 100
# print(f"Low-blur images (<{threshold}): {blur_pct:.2f}%")


import cv2
import numpy as np
import os
import matplotlib.pyplot as plt
from tqdm import tqdm

# -----------------------------
# Image Quality Metrics
# -----------------------------
def compute_metrics(image_path):
    img = cv2.imread(image_path)

    if img is None:
        return None

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    blur = cv2.Laplacian(gray, cv2.CV_64F).var()
    brightness = np.mean(gray)
    contrast = np.std(gray)

    return blur, brightness, contrast


# -----------------------------
# Profile One Dataset Split
# -----------------------------
def profile_split(split_path):

    blur_vals = []
    bright_vals = []
    contrast_vals = []

    for root, _, files in os.walk(split_path):

        for file in tqdm(files, desc=f"Processing {split_path}"):

            if file.lower().endswith((".jpg", ".jpeg", ".png")):

                metrics = compute_metrics(os.path.join(root, file))

                if metrics:
                    blur, bright, contrast = metrics

                    blur_vals.append(blur)
                    bright_vals.append(bright)
                    contrast_vals.append(contrast)

    return np.array(blur_vals), np.array(bright_vals), np.array(contrast_vals)


# -----------------------------
# Plot Histograms
# -----------------------------
def plot_hist(data, title, xlabel):

    plt.figure()

    plt.hist(data, bins=40)

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Count")

    plt.show()


# -----------------------------
# Summary Statistics
# -----------------------------
def summarize(name, arr):

    return {
        "Split": name,
        "Mean": round(np.mean(arr), 2),
        "Std": round(np.std(arr), 2),
        "Min": round(np.min(arr), 2),
        "Max": round(np.max(arr), 2)
    }


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":

    BASE_PATH = "dataset/sugarcane"

    splits = ["train", "val", "test"]

    results = {}

    for split in splits:

        path = os.path.join(BASE_PATH, split)

        blur, bright, contrast = profile_split(path)

        results[split] = {
            "blur": blur,
            "brightness": bright,
            "contrast": contrast
        }

        print(summarize(f"{split.upper()} Blur", blur))
        print(summarize(f"{split.upper()} Brightness", bright))
        print(summarize(f"{split.upper()} Contrast", contrast))
        print("-" * 50)


    # Plot distributions
    for split in splits:

        plot_hist(results[split]["blur"], f"{split.upper()} Blur Distribution", "Blur Score")

        plot_hist(results[split]["brightness"], f"{split.upper()} Brightness Distribution", "Brightness")

        plot_hist(results[split]["contrast"], f"{split.upper()} Contrast Distribution", "Contrast")


    # -----------------------------
    # Quality Percentages
    # -----------------------------
    low_light_pct = (results["train"]["brightness"] < 80).mean() * 100
    print(f"\nLow-light images in TRAIN: {low_light_pct:.2f}%")

    low_contrast_pct = (results["train"]["contrast"] < 30).mean() * 100
    print(f"Low-contrast images in TRAIN: {low_contrast_pct:.2f}%")

    threshold = 100

    blur_pct = (results["train"]["blur"] < threshold).mean() * 100
    print(f"Low-blur images (<{threshold}): {blur_pct:.2f}%")