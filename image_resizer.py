import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from PIL import Image, ImageTk
import os

class ImageResizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("High-Quality Image Resizer")
        self.root.geometry("600x550")
        
        self.img = None
        self.resized_img = None
        self.img_path = ""
        
        # Select Image Button
        self.select_btn = ttk.Button(root, text="Select Image", command=self.select_image)
        self.select_btn.pack(pady=10)
        
        # Canvas for Preview
        self.canvas = tk.Canvas(root, width=400, height=300, bg="gray")
        self.canvas.pack(pady=10)
        
        # Width slider + label
        self.width_frame = ttk.Frame(root)
        self.width_frame.pack(fill='x', padx=20)
        self.width_label = ttk.Label(self.width_frame, text="Width: 0")
        self.width_label.pack(side='left')
        self.width_slider = ttk.Scale(self.width_frame, from_=10, to=2000, orient='horizontal', command=self.update_width_label)
        self.width_slider.pack(fill='x', padx=10)
        
        # Height slider + label
        self.height_frame = ttk.Frame(root)
        self.height_frame.pack(fill='x', padx=20, pady=5)
        self.height_label = ttk.Label(self.height_frame, text="Height: 0")
        self.height_label.pack(side='left')
        self.height_slider = ttk.Scale(self.height_frame, from_=10, to=2000, orient='horizontal', command=self.update_height_label)
        self.height_slider.pack(fill='x', padx=10)
        
        # Output format
        self.format_label = ttk.Label(root, text="Output Format:")
        self.format_label.pack(pady=5)
        self.format_var = tk.StringVar(value="PNG")
        self.format_option = ttk.Combobox(root, textvariable=self.format_var, values=["PNG","JPEG"])
        self.format_option.pack()
        
        # Resize Button
        self.resize_btn = ttk.Button(root, text="Resize & Save", command=self.resize_and_save)
        self.resize_btn.pack(pady=10)
    
    def select_image(self):
        self.img_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")]
        )
        if not self.img_path:
            return
        self.img = Image.open(self.img_path)
        # Set sliders to original size
        self.width_slider.set(self.img.width)
        self.height_slider.set(self.img.height)
        self.update_width_label(self.img.width)
        self.update_height_label(self.img.height)
        self.show_preview(self.img)
    
    def update_width_label(self, val):
        self.width_label.config(text=f"Width: {int(float(val))}")
    
    def update_height_label(self, val):
        self.height_label.config(text=f"Height: {int(float(val))}")
    
    def show_preview(self, img):
        preview = img.copy()
        preview.thumbnail((400,300))
        self.tk_img = ImageTk.PhotoImage(preview)
        self.canvas.delete("all")
        self.canvas.create_image(200,150, image=self.tk_img)
    
    def resize_and_save(self):
        if not self.img:
            messagebox.showerror("Error", "Please select an image first!")
            return
        width = int(self.width_slider.get())
        height = int(self.height_slider.get())
        self.resized_img = self.img.copy()
        self.resized_img = self.resized_img.resize((width, height), Image.LANCZOS)
        
        output_format = self.format_var.get().upper()
        base_name, _ = os.path.splitext(os.path.basename(self.img_path))
        output_path = f"{base_name}_resized.{output_format.lower()}"
        
        if output_format == "JPEG":
            self.resized_img = self.resized_img.convert("RGB")
            self.resized_img.save(output_path, output_format, quality=95)
        else:
            self.resized_img.save(output_path, output_format)
        
        self.show_preview(self.resized_img)
        messagebox.showinfo("Success", f"Image saved as {output_path}")

# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageResizerApp(root)
    root.mainloop()
