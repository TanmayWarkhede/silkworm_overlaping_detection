import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
from detect_and_count import process_image

def upload_image():
    file_path = filedialog.askopenfilename()
    if not file_path:
        return

    result = process_image(file_path)

    result = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(result)
    img = img.resize((600, 400))

    imgtk = ImageTk.PhotoImage(img)
    panel.config(image=imgtk)
    panel.image = imgtk

root = tk.Tk()
root.title("Silkworm Detection System")

btn = tk.Button(root, text="Upload Image", command=upload_image)
btn.pack()

panel = tk.Label(root)
panel.pack()

root.mainloop()