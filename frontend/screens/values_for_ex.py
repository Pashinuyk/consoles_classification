# ЗДЕСЬ ВИДЫ КОНСОЛЕЙ
import tkinter as tk
from tkinter import ttk, messagebox
from backend import database as db
from frontend.theme import BG, TEXT_DARK, WHITE, BLUE_MID, BLUE_LIGHT, BLUE_DARK, TEXT_MID


class ValuesForEx(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._consoles = []
        self._props = []
        self._build()

    def _build(self):
        # ========== ЗАГОЛОВОК (увеличен, по центру) ==========
        tk.Label(
            self, text="Значение для образца", 
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="center", pady=(20, 15))

        # ========== ВЕРХНЯЯ ПАНЕЛЬ: ВЫБОР ВИДА И СВОЙСТВА (ЦЕНТРИРОВАНА) ==========
        top = tk.Frame(self)
        top.pack(anchor="center", pady=(5, 15))

        # Выбор вида
        tk.Label(
            top, text="Вид:", font=("Segoe UI", 12, "bold"),
        ).pack(side="left")

        self._console_var = tk.StringVar()
        self._console_cb = ttk.Combobox(
            top, textvariable=self._console_var,
            state="readonly", width=28, font=("Segoe UI", 11)
        )
        self._console_cb.pack(side="left", padx=(8, 20))
        self._console_cb.bind("<<ComboboxSelected>>", lambda e: self._load_prop_list())

        # Выбор свойства
        tk.Label(
            top, text="Свойство:", font=("Segoe UI", 12, "bold"),
        ).pack(side="left")

        self._prop_var = tk.StringVar()
        self._prop_cb = ttk.Combobox(
            top, textvariable=self._prop_var,
            state="readonly", width=28, font=("Segoe UI", 11)
        )
        self._prop_cb.pack(side="left", padx=8)
        self._prop_cb.bind("<<ComboboxSelected>>", lambda e: self._load_value_editor())

        # ========== ОБЛАСТЬ ДЛЯ РЕДАКТОРА ЗНАЧЕНИЙ ==========
        self._editor_frame = tk.Frame(self)
        self._editor_frame.pack(fill="both", expand=True, padx=25, pady=15)

        self.refresh()

    def refresh(self):
        self._consoles = db.get_console_types()
        self._props = db.get_properties()
        wnames = [w["name"] for w in self._consoles]
        self._console_cb["values"] = wnames
        if wnames and self._console_var.get() not in wnames:
            self._console_var.set(wnames[0])
        self._load_prop_list()

    def _selected_console(self):
        return next((w for w in self._consoles if w["name"] == self._console_var.get()), None)

    def _selected_prop(self):
        return next((p for p in self._props if p["name"] == self._prop_var.get()), None)

    def _load_prop_list(self):
        console = self._selected_console()
        if not console:
            return
        pid_set = set(db.get_console_property_ids(console["id"]))
        available = [p for p in self._props if p["id"] in pid_set]
        names = [p["name"] for p in available]
        self._prop_cb["values"] = names
        if names:
            if self._prop_var.get() not in names:
                self._prop_var.set(names[0])
            self._load_value_editor()
        else:
            self._prop_var.set("")
            for w in self._editor_frame.winfo_children():
                w.destroy()
            tk.Label(
                self._editor_frame,
                text="Для данного вида нет назначенных свойств.\nПерейдите на вкладку \"Описание свойств вида\".",
                font=("Segoe UI", 11),
            ).pack(pady=30)

    def _load_value_editor(self):
        for w in self._editor_frame.winfo_children():
            w.destroy()

        console = self._selected_console()
        prop = self._selected_prop()
        if not console or not prop:
            return
         
        if prop["type"] == 'numeric':
            vals = db.get_property_values(console["id"], prop["id"])
        else:
            vals = db.get_int_property_values(console["id"], prop["id"])

        # ========== ЧИСЛОВОЙ РЕДАКТОР ==========
        if prop["type"] in ("numeric", "int_numeric"):
            main_container = tk.Frame(self._editor_frame)
            main_container.pack(fill="both", expand=True, padx=10, pady=10)

            tk.Label(
                main_container, text=f'Диапазон для "{prop["name"]}":',
                font=("Segoe UI", 13, "bold"),
            ).pack(anchor="center", pady=(0, 20))

            # Поля ввода
            fields_frame = tk.Frame(main_container)
            fields_frame.pack(anchor="center", pady=10)

            tk.Label(fields_frame, text="от", font=("Segoe UI", 12)).pack(side="left", padx=(0, 8))
            self._min_var = tk.StringVar(value=str(vals.get("min", "")) if vals else "")
            min_entry = tk.Entry(
                fields_frame, textvariable=self._min_var, width=12,
                font=("Segoe UI", 12), relief="solid", bd=1, justify="center"
            )
            min_entry.pack(side="left", padx=5)

            tk.Label(fields_frame, text="до", font=("Segoe UI", 12)).pack(side="left", padx=(15, 8))
            self._max_var = tk.StringVar(value=str(vals.get("max", "")) if vals else "")
            max_entry = tk.Entry(
                fields_frame, textvariable=self._max_var, width=12,
                font=("Segoe UI", 12), relief="solid", bd=1, justify="center"
            )
            max_entry.pack(side="left", padx=5)

            # Кнопка сохранения
            save_btn = tk.Button(
                main_container, text="СОХРАНИТЬ", command=self._save_numeric,
                font=("Segoe UI", 12, "bold"), bg=BLUE_MID, fg=WHITE,
                activebackground=BLUE_DARK, activeforeground=WHITE,
                relief="flat", padx=30, pady=10, cursor="hand2"
            )
            save_btn.pack(anchor="center", pady=25)

        # ========== КАТЕГОРИАЛЬНЫЙ РЕДАКТОР ==========
        else:
            main_container = tk.Frame(self._editor_frame)
            main_container.pack(fill="both", expand=True, padx=10, pady=10)

            tk.Label(
                main_container, text=f'Значения "{prop["name"]}" для "{console["name"]}":',
                font=("Segoe UI", 13, "bold"),
            ).pack(anchor="center", pady=(0, 15))

            all_vals = db.get_categorical_values(prop["id"])
            current = set(vals.get("values", []))
            self._cat_vars = []

            # Контейнер для чекбоксов
            checks_container = tk.Frame(main_container)
            checks_container.pack(anchor="center", pady=10)

            for v in all_vals:
                var = tk.BooleanVar(value=v in current)
                chk = tk.Checkbutton(
                    checks_container, text=v, variable=var,
                    font=("Segoe UI", 11),
                    activebackground=BG, selectcolor=WHITE, fg=TEXT_DARK
                )
                chk.pack(anchor="w", pady=3)
                self._cat_vars.append((v, var))

            # Кнопка сохранения
            save_btn = tk.Button(
                main_container, text="СОХРАНИТЬ", command=self._save_categorical,
                font=("Segoe UI", 12, "bold"), bg=BLUE_MID, fg=WHITE,
                activebackground=BLUE_DARK, activeforeground=WHITE,
                relief="flat", padx=30, pady=10, cursor="hand2"
            )
            save_btn.pack(anchor="center", pady=20)

    def _save_numeric(self):
        console = self._selected_console()
        prop = self._selected_prop()
        try:
            if prop["type"] == 'numeric':
                lo = float(self._min_var.get().replace(",", "."))
                hi = float(self._max_var.get().replace(",", "."))
            else:
                lo = int(float(self._min_var.get().replace(",", ".")))
                hi = int(float(self._max_var.get().replace(",", ".")))

            if lo > hi:
                raise ValueError("Минимум не может быть больше максимума")
        except ValueError as error:
            messagebox.showerror("Ошибка", f"Неверный диапазон: {error}")
            return

        if prop["type"] == 'numeric':
            general_range = db.get_numeric_range(prop["id"])
        else:
            general_range = db.get_int_numeric_range(prop["id"])

        if general_range:
            if lo < general_range["min"] or hi > general_range["max"]:
                messagebox.showerror(
                    "Невозможно сохранить",
                    f'Диапазон [{lo}; {hi}] выходит за допустимые пределы '
                    f'[{general_range["min"]}; {general_range["max"]}] '
                    f'для свойства "{prop["name"]}".\n\n'
                    f'Введите значение в пределах допустимого диапазона.'
                )
                return

        if prop["type"] == 'numeric':
            db.set_numeric_value(console["id"], prop["id"], lo, hi)
        else:
            db.set_int_numeric_value(console["id"], prop["id"], lo, hi)

        messagebox.showinfo("Сохранено", "Значение сохранено.")

    def _save_categorical(self):
        console = self._selected_console()
        prop = self._selected_prop()
        if not console or not prop:
            return
        selected_values = [value for value, var in self._cat_vars if var.get()]
        db.set_categorical_values(console["id"], prop["id"], selected_values)
        messagebox.showinfo("Сохранено", "Значения сохранены.")