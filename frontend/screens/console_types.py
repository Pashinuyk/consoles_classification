# ЗДЕСЬ ВИДЫ КОНСОЛЕЙ
import tkinter as tk
from tkinter import ttk, messagebox
from backend import database as db
from frontend.theme import BG, TEXT_DARK, WHITE, BLUE_MID, BLUE_LIGHT, BLUE_DARK, TEXT_MID


class ConsoleTypes(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._build()

    def _build(self):
        # Заголовок
        tk.Label(
            self, text="Список игровых консолей", font=("Segoe UI", 18, "bold"),
           # bg=BG, fg=TEXT_DARK
        ).pack(anchor="center", padx=12, pady=(10, 4))

        # Средняя область: список + скролл
        mid = tk.Frame(self)
        mid.pack(fill="both", expand=True, padx=12)

        self._lb = tk.Listbox(
            mid, font=("Segoe UI", 14), height=14,
            selectmode="single", relief="solid", bd=1,
           # bg=WHITE, fg=TEXT_DARK,
            selectbackground=BLUE_MID, selectforeground=WHITE
        )
        self._lb.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(mid, command=self._lb.yview)
        sb.pack(side="left", fill="y")
        self._lb.configure(yscrollcommand=sb.set)

        # Строка ввода новой записи
        input_row = tk.Frame(self)
        input_row.pack(fill="x", padx=12, pady=(8, 4))

        self._name_var = tk.StringVar()
        tk.Entry(
            input_row, textvariable=self._name_var, width=24,
            font=("Segoe UI", 10), relief="solid", bd=1
        ).pack(side="left", padx=(0, 8))

        # Кнопка "Добавить"
        tk.Button(
            input_row, text="Добавить", command=self._add,
            font=("Segoe UI", 10), bg=BLUE_MID, fg=WHITE,
            activebackground=BLUE_DARK, activeforeground=WHITE,
            relief="flat", padx=12, pady=5, cursor="hand2"
        ).pack(side="left")

        # Кнопка "Удалить"
        btn_row = tk.Frame(self)
        btn_row.pack(fill="x", padx=12, pady=(0, 8))

        tk.Button(
            btn_row, text="Удалить выбранное", command=self._delete,
            font=("Segoe UI", 10), bg=BLUE_MID, fg=WHITE,
            activebackground=BLUE_MID, activeforeground=WHITE,
            relief="flat", padx=12, pady=5, cursor="hand2"
        ).pack(side="left")

        self.refresh()

    def refresh(self):
        self._lb.delete(0, "end")
        self._consoles = db.get_console_types()
        for console in self._consoles:
            self._lb.insert("end", f"  {console['name']}")

    def _add(self):
        name = self._name_var.get().strip()
        if not name:
            return
        try:
            db.add_console_type(name)
            self._name_var.set("")
            self.refresh()
        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    def _delete(self):
        sel = self._lb.curselection()
        if not sel:
            messagebox.showwarning("Внимание", "Выберите вид для удаления.")
            return
        console = self._consoles[sel[0]]
        if messagebox.askyesno("Удаление", f'Удалить "{console["name"]}"? Это удалит все связанные знания.'):
            db.delete_console_type(console["id"])
            self.refresh()