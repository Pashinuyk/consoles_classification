# ЗДЕСЬ ВИДЫ КОНСОЛЕЙ
import tkinter as tk
from tkinter import ttk, messagebox
from backend import database as db
from frontend.theme import BG, TEXT_DARK, WHITE, BLUE_MID, BLUE_LIGHT, BLUE_DARK, TEXT_MID


class FullnessCheck(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._build()

    def _build(self):
        # Заголовок
        tk.Label(
            self, text="Проверка полноты базы знаний", font=("Segoe UI", 18, "bold"),
           # bg=BG, fg=TEXT_DARK
        ).pack(anchor="center", padx=12, pady=(12, 4))

        # Кнопка проверки
        self._check_button = tk.Button(
          self, text="Проверить", command=self._check,
          font=("Segoe UI", 14, "bold"),  # ← увеличен шрифт
          bg=BLUE_MID, fg=WHITE,
          activebackground=BLUE_DARK, activeforeground=WHITE,
          relief="flat", padx=40, pady=12,  # ← увеличены отступы внутри
          cursor="hand2"
        )
        self._check_button.pack(pady=20)

        # Область для вывода результатов
        self._result_frame = tk.Frame(self)
        self._result_frame.pack(fill="both", expand=True, padx=12)

    def refresh(self):
        pass

    def _check(self):
        for w in self._result_frame.winfo_children():
            w.destroy()

        errors = db.check_completeness()

        if not errors:
            tk.Label(
                self._result_frame,
                text="База знаний полна. Все виды и свойства заполнены.",
                font=("Segoe UI", 14),# bg=BG, fg="#2E7D32"
            ).pack(anchor="center", pady=8)
        else:
            tk.Label(
                self._result_frame,
                text=f"Обнаружено ошибок: {len(errors)}",
                font=("Segoe UI", 14, "bold"),# bg=BG, fg="#B71C1C"
            ).pack(anchor="center", pady=(8, 4))
            for err in errors:
                tk.Label(
                    self._result_frame, text=f"  {err}",
                    font=("Segoe UI", 14), #bg=BG, fg=TEXT_MID
                ).pack(anchor="center")