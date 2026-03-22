import os

source_folder = "C:/Users/Tanmay/silkworm_detection_project/Data"
destination_folder = "dataset/images/all"

os.makedirs(destination_folder, exist_ok=True)

images = os.listdir(source_folder)

count = 1

for img in images:

    if img.lower().endswith((".jpg",".jpeg",".png")):

        new_name = f"silkworm_{count:04d}.jpg"

        old_path = os.path.join(source_folder, img)
        new_path = os.path.join(destination_folder, new_name)

        os.rename(old_path, new_path)

        count += 1

print("All images renamed successfully.")