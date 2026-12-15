import math
import random
import socket
import string
import time
import tkinter as tk
from tkinter import filedialog, messagebox

def proje_4(win):
    win.title("4. Vücut Kitle İndeksi (VKİ)")
    tk.Label(win, text="Kilo (kg):").pack()
    kilo = tk.Entry(win)
    kilo.pack()
    tk.Label(win, text="Boy (cm - Örn: 175):").pack()
    boy = tk.Entry(win)
    boy.pack()
    lbl = tk.Label(win, text="", font=("Arial", 11, "bold"))
    lbl.pack(pady=10)

    def hesapla():
        try:
            k = float(kilo.get())
            b = float(boy.get()) / 100
            vki = round(k / (b * b), 2)
            durum = (
                "Zayıf"
                if vki < 18.5
                else "Normal" if vki < 25 else "Kilolu" if vki < 30 else "Obez"
            )
            lbl.config(text=f"VKİ: {vki} ({durum})")
        except Exception:
            lbl.config(text="Lütfen geçerli sayı girin!")

    tk.Button(win, text="Hesapla", command=hesapla).pack(pady=5)


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("340x280")
    proje_4(root)
    root.mainloop()
