import os
import shutil
from sklearn.model_selection import train_test_split

image_dir = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/images/all"
label_dir = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/labels/all"

train_img = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/images/train"
val_img = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/images/val"
test_img = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/images/test"

train_lbl = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/labels/train"
val_lbl = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/labels/val"
test_lbl = "C:/Users/Tanmay/silkworm_detection_project/scripts/dataset/labels/test"

for d in [train_img,val_img,test_img,train_lbl,val_lbl,test_lbl]:
    os.makedirs(d, exist_ok=True)

images = [f for f in os.listdir(image_dir) if f.endswith(".jpg")]

train, temp = train_test_split(images, test_size=0.2, random_state=42)
val, test = train_test_split(temp, test_size=0.5)

def move(files,img_dst,lbl_dst):

    for f in files:

        shutil.copy(os.path.join(image_dir,f),img_dst)

        label = f.replace(".jpg",".txt")

        src_label = os.path.join(label_dir,label)

        if os.path.exists(src_label):
            shutil.copy(src_label,lbl_dst)
        else:
            print(f"Label missing for {f}")

move(train,train_img,train_lbl)
move(val,val_img,val_lbl)
move(test,test_img,test_lbl)

print("Dataset split completed")