# import os

# TRAIN_DIR = "dataset/cotton/train"

# classes = ["ballworm", "healthy", "Whitefly"]

# print("\nTRAIN SET CLASS DISTRIBUTION\n")

# total_images = 0
# class_counts = {}

# for cls in classes:
#     cls_path = os.path.join(TRAIN_DIR, cls)

#     if not os.path.exists(cls_path):
#         print(f"❌ Folder not found: {cls}")
#         continue

#     count = len([
#         img for img in os.listdir(cls_path)
#         if img.lower().endswith((".jpg", ".jpeg", ".png"))
#     ])

#     class_counts[cls] = count
#     total_images += count

#     print(f"{cls}: {count}")

# print("\n----------------------------")
# print(f"Total TRAIN images: {total_images}")


import os

TRAIN_DIR = "dataset/sugarcane/train"

classes = ["Healthy", "Mosaic", "RedRot"]

print("\nTRAIN SET CLASS DISTRIBUTION\n")

total_images = 0
class_counts = {}

for cls in classes:
    cls_path = os.path.join(TRAIN_DIR, cls)

    if not os.path.exists(cls_path):
        print(f"❌ Folder not found: {cls}")
        continue

    count = len([
        img for img in os.listdir(cls_path)
        if img.lower().endswith((".jpg", ".jpeg", ".png"))
    ])

    class_counts[cls] = count
    total_images += count

    print(f"{cls}: {count}")

print("\n----------------------------")
print(f"Total TRAIN images: {total_images}")