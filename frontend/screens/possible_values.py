# ЗДЕСЬ ВИДЫ КОНСОЛЕЙ
import tkinter as tk
from tkinter import ttk, messagebox
from backend import database as db
from frontend.theme import BG, TEXT_DARK, WHITE, BLUE_MID, BLUE_LIGHT, BLUE_DARK, TEXT_MID


class PossibleValues(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._props = []
        self._values = []
        self._build()

    def _build(self):
        # ========== ЗАГОЛОВОК (увеличен) ==========
        tk.Label(
            self, text="Диапазоны значений свойств", 
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="center", pady=(20, 10))

        # ========== ВЕРХНЯЯ ПАНЕЛЬ: ВЫБОР СВОЙСТВА ==========
        top = tk.Frame(self)
        top.pack(anchor="center", pady=(10, 15))  # ← anchor="center"

        tk.Label(
            top, text="Выберите свойство:", 
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left")

        self._prop_var = tk.StringVar()
        self._prop_cb = ttk.Combobox(
            top, textvariable=self._prop_var,
            state="readonly", width=35, font=("Segoe UI", 11)
        )
        self._prop_cb.pack(side="left", padx=15)
        self._prop_cb.bind("<<ComboboxSelected>>", lambda e: self._load_editor())

        # ========== ОБЛАСТЬ ДЛЯ РЕДАКТОРА ==========
        self._editor_frame = tk.Frame(self)
        self._editor_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.refresh()

    def refresh(self):
        self._props = db.get_properties()
        names = [p["name"] for p in self._props]
        self._prop_cb["values"] = names
        if names and self._prop_var.get() not in names:
            self._prop_var.set(names[0])
        self._load_editor()

    def _selected_prop(self):
        return next((p for p in self._props if p["name"] == self._prop_var.get()), None)

    def _load_editor(self):
        for widget in self._editor_frame.winfo_children():
            widget.destroy()

        prop = self._selected_prop()
        if not prop:
            return

        if prop["type"] in ("numeric", "int_numeric"):
            self._build_numeric_editor(prop)
        else:
            self._build_categorical_editor(prop)

    # ========== ЧИСЛОВОЙ РЕДАКТОР (УВЕЛИЧЕН) ==========
    def _build_numeric_editor(self, prop):
        # Контейнер для всего содержимого с отступами
        main_container = tk.Frame(self._editor_frame)
        main_container.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Label(
            main_container, text="Установите допустимый диапазон значений:", 
            font=("Segoe UI", 13, "bold"),
        ).pack(anchor="center", pady=(0, 20))

        # Контейнер для полей ввода (центрирован)
        fields_frame = tk.Frame(main_container)
        fields_frame.pack(anchor="center", pady=10)

        # Поле "от"
        tk.Label(fields_frame, text="от", font=("Segoe UI", 12)).pack(side="left", padx=(0, 8))
        
        if prop["type"] == "numeric":
            stored = db.get_numeric_range(prop["id"])
        else:
            stored = db.get_int_numeric_range(prop["id"])

        self._range_min_var = tk.StringVar(value=str(stored.get("min", "")) if stored else "")
        min_entry = tk.Entry(
            fields_frame, textvariable=self._range_min_var, width=12,
            font=("Segoe UI", 12), relief="solid", bd=1, justify="center"
        )
        min_entry.pack(side="left", padx=5)

        # Поле "до"
        tk.Label(fields_frame, text="до", font=("Segoe UI", 12)).pack(side="left", padx=(15, 8))
        
        self._range_max_var = tk.StringVar(value=str(stored.get("max", "")) if stored else "")
        max_entry = tk.Entry(
            fields_frame, textvariable=self._range_max_var, width=12,
            font=("Segoe UI", 12), relief="solid", bd=1, justify="center"
        )
        max_entry.pack(side="left", padx=5)

        # Кнопка сохранения (увеличенная, центрированная)
        save_btn = tk.Button(
            main_container, text="СОХРАНИТЬ ДИАПАЗОН", 
            command=lambda: self._save_numeric_range(prop),
            font=("Segoe UI", 12, "bold"), bg=BLUE_MID, fg=WHITE,
            activebackground=BLUE_DARK, activeforeground=WHITE,
            relief="flat", padx=35, pady=12, cursor="hand2"
        )
        save_btn.pack(anchor="center", pady=25)

    # ========== КАТЕГОРИАЛЬНЫЙ РЕДАКТОР (УВЕЛИЧЕН) ==========
    def _build_categorical_editor(self, prop):
        main_container = tk.Frame(self._editor_frame)
        main_container.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Label(
            main_container, text="Управление возможными значениями:", 
            font=("Segoe UI", 13, "bold"),
        ).pack(anchor="center", pady=(0, 15))

        # ===== СТРОКА ДОБАВЛЕНИЯ (центрирована) =====
        add_frame = tk.Frame(main_container)
        add_frame.pack(anchor="center", pady=10)

        self._new_value_var = tk.StringVar()
        new_entry = tk.Entry(
            add_frame, textvariable=self._new_value_var, width=30,
            font=("Segoe UI", 11), relief="solid", bd=1
        )
        new_entry.pack(side="left", padx=(0, 15))

        add_btn = tk.Button(
            add_frame, text="ДОБАВИТЬ", command=lambda: self._add_categorical(prop),
            font=("Segoe UI", 10, "bold"), bg=BLUE_MID, fg=WHITE,
            activebackground=BLUE_DARK, activeforeground=WHITE,
            relief="flat", padx=20, pady=6, cursor="hand2"
        )
        add_btn.pack(side="left")

        # ===== СПИСОК ЗНАЧЕНИЙ (увеличен) =====
        list_frame = tk.Frame(main_container)
        list_frame.pack(fill="both", expand=True, pady=15, padx=20)

        self._lb = tk.Listbox(
            list_frame, font=("Segoe UI", 11), height=12,
            selectmode="single", relief="solid", bd=1,
            bg=WHITE, fg=TEXT_DARK,
            selectbackground=BLUE_MID, selectforeground=WHITE
        )
        self._lb.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(list_frame, command=self._lb.yview)
        sb.pack(side="left", fill="y")
        self._lb.configure(yscrollcommand=sb.set)

        # ===== КНОПКА УДАЛЕНИЯ (центрирована) =====
        del_btn = tk.Button(
            main_container, text="УДАЛИТЬ ВЫБРАННОЕ", 
            command=lambda: self._delete_categorical(prop),
            font=("Segoe UI", 10, "bold"), bg=BLUE_LIGHT, fg=TEXT_DARK,
            activebackground=BLUE_MID, activeforeground=WHITE,
            relief="flat", padx=25, pady=8, cursor="hand2"
        )
        del_btn.pack(anchor="center", pady=15)

        self._load_categorical_values(prop)

    def _load_categorical_values(self, prop):
        self._lb.delete(0, "end")
        self._values = db.get_categorical_values(prop["id"])
        for value in self._values:
            self._lb.insert("end", f"  {value}")

    # ========== СОХРАНЕНИЕ (функциональность без изменений) ==========
    def _save_numeric_range(self, prop):
        try:
            if prop["type"] == 'numeric':
                range_min = float(self._range_min_var.get().replace(",", "."))
                range_max = float(self._range_max_var.get().replace(",", "."))
            else:
                range_min = int(float(self._range_min_var.get().replace(",", ".")))
                range_max = int(float(self._range_max_var.get().replace(",", ".")))

            if range_min > range_max:
                raise ValueError("Минимум не может быть больше максимума")
        except ValueError as error:
            messagebox.showerror("Ошибка", f"Неверный диапазон: {error}")
            return

        console_types = db.get_console_types()
        violations = []
        for console in console_types:
            if prop["type"] == 'numeric':
                stored = db.get_property_values(console["id"], prop["id"])
            else:
                stored = db.get_int_property_values(console["id"], prop["id"])

            if not stored:
                continue
            if stored["min"] < range_min or stored["max"] > range_max:
                violations.append(f'  - "{console["name"]}": [{stored["min"]}; {stored["max"]}]')

        if violations:
            messagebox.showerror(
                "Невозможно сохранить",
                f'Следующие виды уже имеют значения вне нового диапазона [{range_min}; {range_max}]:\n\n'
                + "\n".join(violations)
                + "\n\nСначала скорректируйте значения этих видов во вкладке \"Значение для вида\"."
            )
            return

        if prop["type"] == 'numeric':
            db.set_numeric_range(prop["id"], range_min, range_max)
        else:
            db.set_int_numeric_range(prop["id"], range_min, range_max)

        messagebox.showinfo("Сохранено", "Диапазон сохранён.")

    def _add_categorical(self, prop):
        value = self._new_value_var.get().strip()
        if not value:
            return
        db.add_categorical_value(prop["id"], value)
        self._new_value_var.set("")
        self._load_categorical_values(prop)

    def _delete_categorical(self, prop):
        sel = self._lb.curselection()
        if not sel:
            messagebox.showwarning("Внимание", "Выберите значение для удаления.")
            return
        db.delete_categorical_value(prop["id"], self._values[sel[0]])
        self._load_categorical_values(prop)