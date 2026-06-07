import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk, ImageOps
import os

TARGET_W = 128
TARGET_H = 96
IMAGE_W = 106
IMAGE_H = 96

LANGS = {
    "English": {
        "title": "Pico Launcher Cover Converter",
        "open": "Open image",
        "convert": "Convert cover",
        "save": "Save BMP",
        "language": "Language",
        "original": "Original",
        "converted": "Converted",
        "status_ready": "Open an image to begin.",
        "status_loaded": "Image loaded: {}",
        "status_done": "Cover converted to 128x96 BMP 8 bpp.",
        "status_saved": "Cover saved: {}",
        "warn_open": "Please open an image first.",
        "warn_convert": "Please convert the image first.",
        "error_open": "Could not open the image.\n\n{}",
        "error_convert": "Conversion failed.\n\n{}",
        "error_save": "Could not save the BMP.\n\n{}",
        "done": "Done",
        "saved_ok": "BMP saved successfully."
    },
    "Français": {
        "title": "Convertisseur de cover Pico Launcher",
        "open": "Ouvrir image",
        "convert": "Convertir cover",
        "save": "Enregistrer BMP",
        "language": "Langue",
        "original": "Original",
        "converted": "Converti",
        "status_ready": "Ouvre une image pour commencer.",
        "status_loaded": "Image chargée : {}",
        "status_done": "Cover convertie en BMP 128x96 8 bpp.",
        "status_saved": "Cover enregistrée : {}",
        "warn_open": "Ouvre d'abord une image.",
        "warn_convert": "Convertis d'abord l'image.",
        "error_open": "Impossible d'ouvrir l'image.\n\n{}",
        "error_convert": "Conversion impossible.\n\n{}",
        "error_save": "Impossible d'enregistrer le BMP.\n\n{}",
        "done": "Terminé",
        "saved_ok": "BMP enregistré avec succès."
    },
    "Español": {
        "title": "Convertidor de covers para Pico Launcher",
        "open": "Abrir imagen",
        "convert": "Convertir cover",
        "save": "Guardar BMP",
        "language": "Idioma",
        "original": "Original",
        "converted": "Convertido",
        "status_ready": "Abre una imagen para empezar.",
        "status_loaded": "Imagen cargada: {}",
        "status_done": "Cover convertida a BMP 128x96 8 bpp.",
        "status_saved": "Cover guardada: {}",
        "warn_open": "Abre una imagen primero.",
        "warn_convert": "Convierte la imagen primero.",
        "error_open": "No se pudo abrir la imagen.\n\n{}",
        "error_convert": "La conversión falló.\n\n{}",
        "error_save": "No se pudo guardar el BMP.\n\n{}",
        "done": "Hecho",
        "saved_ok": "BMP guardado correctamente."
    },
    "日本語": {
        "title": "Pico Launcher カバー変換ツール",
        "open": "画像を開く",
        "convert": "カバーに変換",
        "save": "BMPを保存",
        "language": "言語",
        "original": "元画像",
        "converted": "変換後",
        "status_ready": "画像を開いてください。",
        "status_loaded": "画像を読み込みました: {}",
        "status_done": "カバーを128x96 BMP 8 bppに変換しました。",
        "status_saved": "カバーを保存しました: {}",
        "warn_open": "先に画像を開いてください。",
        "warn_convert": "先に画像を変換してください。",
        "error_open": "画像を開けませんでした。\n\n{}",
        "error_convert": "変換に失敗しました。\n\n{}",
        "error_save": "BMPを保存できませんでした。\n\n{}",
        "done": "完了",
        "saved_ok": "BMPの保存が完了しました。"
    }
}

class PicoCoverConverter:
    def __init__(self, root):
        self.root = root
        self.lang_name = "English"
        self.t = LANGS[self.lang_name]

        self.original = None
        self.result = None

        self.root.title(self.t["title"])

        top = tk.Frame(root)
        top.pack(pady=8)

        self.open_btn = tk.Button(top, text=self.t["open"], command=self.open_image)
        self.open_btn.pack(side=tk.LEFT, padx=5)

        self.convert_btn = tk.Button(top, text=self.t["convert"], command=self.convert_cover)
        self.convert_btn.pack(side=tk.LEFT, padx=5)

        self.save_btn = tk.Button(top, text=self.t["save"], command=self.save_bmp)
        self.save_btn.pack(side=tk.LEFT, padx=5)

        lang_frame = tk.Frame(root)
        lang_frame.pack(pady=(0, 8))

        self.current_filename = None

        self.lang_label = tk.Label(lang_frame, text=f'{self.t["language"]}:')
        self.lang_label.pack(side=tk.LEFT, padx=(0, 6))

        self.lang_var = tk.StringVar(value=self.lang_name)
        self.lang_menu = ttk.Combobox(
            lang_frame,
            textvariable=self.lang_var,
            values=list(LANGS.keys()),
            state="readonly",
            width=14
        )
        self.lang_menu.pack(side=tk.LEFT)
        self.lang_menu.bind("<<ComboboxSelected>>", self.change_language)

        self.status = tk.Label(root, text=self.t["status_ready"])
        self.status.pack(pady=(0, 8))

        preview = tk.Frame(root)
        preview.pack(padx=10, pady=10)

        left_box = tk.Frame(preview)
        left_box.pack(side=tk.LEFT, padx=10)

        right_box = tk.Frame(preview)
        right_box.pack(side=tk.LEFT, padx=10)

        self.left_title = tk.Label(left_box, text=self.t["original"])
        self.left_title.pack()

        self.right_title = tk.Label(right_box, text=self.t["converted"])
        self.right_title.pack()

        self.left_label = tk.Label(left_box)
        self.left_label.pack()

        self.right_label = tk.Label(right_box)
        self.right_label.pack()

    def change_language(self, event=None):
        self.lang_name = self.lang_var.get()
        self.t = LANGS[self.lang_name]

        self.root.title(self.t["title"])
        self.open_btn.config(text=self.t["open"])
        self.convert_btn.config(text=self.t["convert"])
        self.save_btn.config(text=self.t["save"])
        self.lang_label.config(text=f'{self.t["language"]}:')
        self.left_title.config(text=self.t["original"])
        self.right_title.config(text=self.t["converted"])

        if self.original is None and self.result is None:
            self.status.config(text=self.t["status_ready"])

        if self.current_filename is not None:
            self.status.config(text=self.t["status_loaded"].format(self.current_filename))

    def open_image(self):
        path = filedialog.askopenfilename(
            title=self.t["open"],
            filetypes=[
                ("Images", "*.png *.jpg *.jpeg *.bmp *.webp"),
                ("All files", "*.*")
            ]
        )
        if not path:
            return

        try:
            self.original = Image.open(path).convert("RGB")
            self.result = None
            self.show_preview(self.original, self.left_label)
            self.right_label.config(image="")
            self.right_label.image = None
            self.current_filename = os.path.basename(path)
            self.status.config(text=self.t["status_loaded"].format(self.current_filename))
        except Exception as e:
            messagebox.showerror("Error", self.t["error_open"].format(e))

    def make_cover(self, img):
        fitted = ImageOps.fit(
            img,
            (IMAGE_W, IMAGE_H),
            method=Image.Resampling.LANCZOS,
            centering=(0.5, 0.5)
        )

        full = Image.new("RGB", (TARGET_W, TARGET_H), (0, 0, 0))
        full.paste(fitted, (0, 0))

        pal = full.quantize(
            colors=256,
            method=Image.Quantize.MEDIANCUT,
            dither=Image.Dither.FLOYDSTEINBERG
        )

        return pal

    def convert_cover(self):
        if self.original is None:
            messagebox.showwarning("Warning", self.t["warn_open"])
            return

        try:
            self.result = self.make_cover(self.original)
            self.show_preview(self.result.convert("RGB"), self.right_label)
            self.status.config(text=self.t["status_done"])
        except Exception as e:
            messagebox.showerror("Error", self.t["error_convert"].format(e))

    def save_bmp(self):
        if self.result is None:
            messagebox.showwarning("Warning", self.t["warn_convert"])
            return

        path = filedialog.asksaveasfilename(
            title=self.t["save"],
            defaultextension=".bmp",
            filetypes=[("BMP", "*.bmp")]
        )
        if not path:
            return

        try:
            self.result.save(path, format="BMP")
            self.status.config(text=self.t["status_saved"].format(os.path.basename(path)))
            messagebox.showinfo(self.t["done"], self.t["saved_ok"])
        except Exception as e:
            messagebox.showerror("Error", self.t["error_save"].format(e))

    def show_preview(self, img, label):
        preview = img.copy()
        preview.thumbnail((300, 220))
        tk_img = ImageTk.PhotoImage(preview)
        label.config(image=tk_img)
        label.image = tk_img

if __name__ == "__main__":
    root = tk.Tk()
    app = PicoCoverConverter(root)
    root.mainloop()