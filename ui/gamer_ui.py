import tkinter as tk
from tkinter import ttk
from core.monitor import obtener_cpu, obtener_ram, obtener_disco


class SmartPCUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SMART PC - Gamer Mode")
        self.root.geometry("520x480")
        self.root.configure(bg="#0b0b0b")
        self.root.resizable(False, False)

        # ===== ESTILOS =====
        self.style = ttk.Style()
        self.style.theme_use("default")
        self.configurar_estilos()

        # ===== UI =====
        self.crear_widgets()

        # ===== LOOP =====
        self.actualizar()

    # ---------------------------------------------------
    # 🎨 ESTILOS RGB
    # ---------------------------------------------------
    def configurar_estilos(self):

        self.style.configure(
            "green.Horizontal.TProgressbar",
            troughcolor="#1a1a1a",
            background="#00ff88",
            thickness=22
        )

        self.style.configure(
            "yellow.Horizontal.TProgressbar",
            troughcolor="#1a1a1a",
            background="#ffaa00",
            thickness=22
        )

        self.style.configure(
            "red.Horizontal.TProgressbar",
            troughcolor="#1a1a1a",
            background="#ff3b3b",
            thickness=22
        )

    # ---------------------------------------------------
    # 🧱 CREAR INTERFAZ
    # ---------------------------------------------------
    def crear_widgets(self):

        titulo = tk.Label(
            self.root,
            text="SMART PC MONITOR",
            fg="#00ffcc",
            bg="#0b0b0b",
            font=("Consolas", 24, "bold")
        )
        titulo.pack(pady=25)

        subtitulo = tk.Label(
            self.root,
            text="Gamer RGB Performance Mode",
            fg="#888888",
            bg="#0b0b0b",
            font=("Consolas", 10)
        )
        subtitulo.pack(pady=5)

        # Guardamos referencias
        self.barras = {}

        self.barras["CPU"] = self.crear_bloque_metrica("CPU")
        self.barras["RAM"] = self.crear_bloque_metrica("RAM")
        self.barras["DISCO"] = self.crear_bloque_metrica("DISCO")

    # ---------------------------------------------------
    # 📊 BLOQUE DE MÉTRICA
    # ---------------------------------------------------
    def crear_bloque_metrica(self, nombre):

        frame = tk.Frame(self.root, bg="#0b0b0b")
        frame.pack(pady=12, fill="x", padx=40)

        info_frame = tk.Frame(frame, bg="#0b0b0b")
        info_frame.pack(fill="x")

        label_nom = tk.Label(
            info_frame,
            text=nombre,
            fg="white",
            bg="#0b0b0b",
            font=("Consolas", 12, "bold")
        )
        label_nom.pack(side="left")

        label_val = tk.Label(
            info_frame,
            text="0%",
            fg="#00ffcc",
            bg="#0b0b0b",
            font=("Consolas", 12)
        )
        label_val.pack(side="right")

        barra = ttk.Progressbar(
            frame,
            orient="horizontal",
            mode="determinate",
            length=420,
            style="green.Horizontal.TProgressbar"
        )
        barra.pack(pady=6, fill="x")

        return {
            "progreso": barra,
            "porcentaje": label_val
        }

    # ---------------------------------------------------
    # 🎯 COLOR SEGÚN USO
    # ---------------------------------------------------
    def asignar_estilo(self, valor):

        if valor < 60:
            return "green.Horizontal.TProgressbar", "#00ffcc"

        elif valor < 85:
            return "yellow.Horizontal.TProgressbar", "#ffaa00"

        else:
            return "red.Horizontal.TProgressbar", "#ff4444"

    # ---------------------------------------------------
    # 🔄 ACTUALIZACIÓN EN TIEMPO REAL
    # ---------------------------------------------------
    def actualizar(self):

        datos = {
            "CPU": obtener_cpu(),
            "RAM": obtener_ram(),
            "DISCO": obtener_disco()
        }

        for nombre, valor in datos.items():

            barra = self.barras[nombre]["progreso"]
            label = self.barras[nombre]["porcentaje"]

            barra["value"] = valor
            label["text"] = f"{valor}%"

            estilo, color_texto = self.asignar_estilo(valor)

            barra.configure(style=estilo)
            label.configure(fg=color_texto)

        # refresca cada segundo
        self.root.after(1000, self.actualizar)


# ---------------------------------------------------
# 🚀 MAIN
# ---------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartPCUI(root)
    root.mainloop()
