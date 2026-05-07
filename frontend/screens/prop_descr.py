# ЗДЕСЬ ВИДЫ КОНСОЛЕЙ
import tkinter as tk
from tkinter import ttk, messagebox
from backend import database as db
from frontend.theme import BG, TEXT_DARK, WHITE, BLUE_MID, BLUE_LIGHT, BLUE_DARK, TEXT_MID


class PropertiesDescr(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._consoles = []
        self._props = []
        self._check_vars = []
        self._build()

    def _build(self):
        # ========== ЗАГОЛОВОК (увеличен, по центру) ==========
        tk.Label(
            self, text="Свойства у образца", 
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="center", pady=(20, 15))

        # ========== ВЕРХНЯЯ ПАНЕЛЬ: ВЫБОР ВИДА (ЦЕНТРИРОВАНА) ==========
        top = tk.Frame(self)
        top.pack(anchor="center", pady=(5, 15))

        tk.Label(
            top, text="Выберите вид:", font=("Segoe UI", 12, "bold"),
        ).pack(side="left")

        self._console_var = tk.StringVar()
        self._console_cb = ttk.Combobox(
            top, textvariable=self._console_var,
            state="readonly", width=35, font=("Segoe UI", 11)
        )
        self._console_cb.pack(side="left", padx=15)
        self._console_cb.bind("<<ComboboxSelected>>", lambda e: self._load_props())

        # ========== ЗАГОЛОВОК СПИСКА СВОЙСТВ (увеличен, центрирован) ==========
        tk.Label(
            self, text="Отметьте свойства, характерные для этого вида:", 
            font=("Segoe UI", 13, "bold"),
        ).pack(anchor="center", pady=(15, 10))

        # ========== ОБЛАСТЬ ДЛЯ ЧЕКБОКСОВ (центрирована) ==========
        self._checks_frame = tk.Frame(self)
        self._checks_frame.pack(fill="both", expand=True, padx=30, pady=10)

        # ========== КНОПКА СОХРАНЕНИЯ (увеличенная, центрированная) ==========
        save_btn = tk.Button(
            self, text="СОХРАНИТЬ", command=self._save,
            font=("Segoe UI", 12, "bold"), bg=BLUE_MID, fg=WHITE,
            activebackground=BLUE_DARK, activeforeground=WHITE,
            relief="flat", padx=35, pady=12, cursor="hand2"
        )
        save_btn.pack(anchor="center", pady=20)

        self.refresh()

    def refresh(self):
        self._consoles = db.get_console_types()
        self._props = db.get_properties()
        names = [w["name"] for w in self._consoles]
        self._console_cb["values"] = names
        if names and self._console_var.get() not in names:
            self._console_var.set(names[0])
        self._load_props()

    def _selected_console(self):
        return next((w for w in self._consoles if w["name"] == self._console_var.get()), None)

    def _load_props(self):
        for w in self._checks_frame.winfo_children():
            w.destroy()
        self._check_vars.clear()

        console = self._selected_console()
        if not console:
            return

        # Создаём контейнер для чекбоксов с центрированием
        checks_container = tk.Frame(self._checks_frame)
        checks_container.pack(anchor="center")

        assigned = set(db.get_console_property_ids(console["id"]))
        for prop in self._props:
            var = tk.BooleanVar(value=prop["id"] in assigned)
            chk = tk.Checkbutton(
                checks_container, text=prop["name"],
                variable=var, font=("Segoe UI", 11),
                activebackground=BG, selectcolor=WHITE
            )
            chk.pack(anchor="w", pady=4)
            self._check_vars.append((prop["id"], var))

    def _save(self):
        console = self._selected_console()
        if not console:
            return
        db.set_console_properties(console["id"], [pid for pid, var in self._check_vars if var.get()])
        messagebox.showinfo("Сохранено", f'Свойства вида "{console["name"]}" сохранены.')