# ui/components/log_table.py

import customtkinter as ctk
import tkinter as tk
from tkinter import ttk

class LogTable(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color="#0d0d1a",
                         corner_radius=8, **kwargs)
        self._build()

    def _build(self):
        # Cabecera
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=14, pady=(10, 4))

        ctk.CTkLabel(header,
                     text="CALCULATION LOG (SAMPLING 10%)",
                     font=ctk.CTkFont(size=9),
                     text_color="#888aaa").pack(side="left")

        self.info_label = ctk.CTkLabel(header,
                                       text="",
                                       font=ctk.CTkFont(size=9),
                                       text_color="#555577")
        self.info_label.pack(side="right")

        # Estilo oscuro para el Treeview
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Newton.Treeview",
                        background="#0d0d1a",
                        foreground="#aaaacc",
                        fieldbackground="#0d0d1a",
                        rowheight=36,
                        font=("Arial", 11),
                        borderwidth=0)
        style.configure("Newton.Treeview.Heading",
                        background="#13131f",
                        foreground="#666888",
                        font=("Arial", 9, "bold"),
                        relief="flat",
                        borderwidth=0)
        style.map("Newton.Treeview",
                  background=[("selected", "#1a1a3a")],
                  foreground=[("selected", "#ffffff")])

        # Treeview con columnas
        columns = ("timestamp", "temp", "dT_dt", "status")
        self.tree = ttk.Treeview(self,
                                  columns=columns,
                                  show="headings",
                                  style="Newton.Treeview",
                                  height=6)

        self.tree.heading("timestamp", text="TIMESTAMP")
        self.tree.heading("temp",      text="TEMP (°C)")
        self.tree.heading("dT_dt",     text="ΔT / DT")
        self.tree.heading("status",    text="STATUS")

        self.tree.column("timestamp", width=200, anchor="center")
        self.tree.column("temp",      width=200, anchor="center")
        self.tree.column("dT_dt",     width=200, anchor="center")
        self.tree.column("status",    width=160, anchor="center")

        # Tags de color por status
        self.tree.tag_configure("INITIAL",   foreground="#4fc3f7")
        self.tree.tag_configure("THRESHOLD", foreground="#ffd700")
        self.tree.tag_configure("STABLE",    foreground="#aaaacc")

        # Scrollbar
        scrollbar = ctk.CTkScrollbar(self, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True,
                       padx=(14, 0), pady=(0, 10))
        scrollbar.pack(side="right", fill="y",
                       padx=(0, 8), pady=(0, 10))

    def update_table(self, tabla_log, n_puntos, paso):
        """Limpia y rellena la tabla con los nuevos datos."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        self.info_label.configure(
            text=f"Total Points: {n_puntos}  |  Step: {paso:.2f} min")

        for row in tabla_log:
            self.tree.insert("", "end",
                             values=(
                                 f"{row['timestamp']:.2f}",
                                 f"{row['temp']:.3f}",
                                 f"{row['dT_dt']:.3f}",
                                 row["status"],
                             ),
                             tags=(row["status"],))

    def clear_table(self):
        """Limpia todas las filas."""
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.info_label.configure(text="")