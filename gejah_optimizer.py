
import customtkinter as ctk
import psutil
import os
import shutil
import subprocess

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("700x500")
app.title("GEJAH OPTIMIZE GAMING")

title = ctk.CTkLabel(
    app,
    text="GEJAH OPTIMIZE GAMING",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)

ram_label = ctk.CTkLabel(
    app,
    text="RAM Usage: 0%",
    font=("Arial", 18)
)
ram_label.pack(pady=10)

def optimize():

    try:
        temp = os.environ['TEMP']

        for file in os.listdir(temp):

            path = os.path.join(temp, file)

            try:
                if os.path.isfile(path):
                    os.remove(path)
                else:
                    shutil.rmtree(path)
            except:
                pass
    except:
        pass

    try:
        subprocess.call("ipconfig /flushdns", shell=True)
    except:
        pass

    status.configure(text="SYSTEM OPTIMIZED")

def clean_ram():

    memory = psutil.virtual_memory()

    ram_label.configure(
        text=f"RAM Usage: {memory.percent}%"
    )

boost_btn = ctk.CTkButton(
    app,
    text="FPS BOOST",
    width=250,
    height=60,
    font=("Arial", 20, "bold"),
    command=optimize
)

boost_btn.pack(pady=20)

ram_btn = ctk.CTkButton(
    app,
    text="RAM CLEANER",
    width=220,
    height=50,
    font=("Arial", 18),
    command=clean_ram
)

ram_btn.pack(pady=10)

status = ctk.CTkLabel(
    app,
    text="SYSTEM READY",
    font=("Arial", 16)
)

status.pack(pady=20)

app.mainloop()
