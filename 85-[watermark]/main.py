from tkinter import *
from tkinter import filedialog

from PIL import Image, ImageTk

file_path = None
watermark_path = "watermark.webp"
tk_image = None
PIL_img = None

def upload_img():
    global file_path
    file_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.webp")]
    )

def upload_mark():
    global watermark_path
    watermark_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.webp")]
    )

def check_container():
    if file_path is None:
        return
    check_img(file_path, watermark_path)


def check_img(path, mark):
    global tk_image, PIL_img

    window.geometry("")

    PIL_img = Image.open(path).convert("RGBA")
    WATERMARK_IMG = Image.open(mark).convert("RGBA")

    o_width, o_height = PIL_img.size
    size = (800, (int(o_height / o_width * 800)))

    PIL_img = PIL_img.resize(size, Image.Resampling.LANCZOS)
    PIL_img.paste(WATERMARK_IMG, (0, 0), mask=WATERMARK_IMG)

    tk_image = ImageTk.PhotoImage(PIL_img)

    label.config(image=tk_image)

def download():
    save_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG file", "*.png"), ("JPEG file", "*.jpg"), ("All files", "*.*")]
    )
    if save_path and tk_image:
        if save_path.lower().endswith((".jpg", ".jpeg")):
            PIL_img.convert("RGB").save(save_path)
        else:
            PIL_img.save(save_path)

window = Tk()
window.config(width=400, height=300)
window.geometry("600x400")
window.title("Image Watermarker")

upload_img_btn = Button(window, text="Upload Image", command=upload_img)
upload_img_btn.pack()

upload_mark_btn = Button(window, text="Upload Watermark", command=upload_mark)
upload_mark_btn.pack()

run_btn = Button(window, text="Do Magic", command=check_container)
run_btn.pack()

save_btn = Button(window, text="Download Image", command=download)
save_btn.pack()

label = Label(window)
label.pack()

window.mainloop()