import tkinter as tk
from tkinter import ttk, messagebox
from backend import db_manager
from frontend.theme import BLUE_DARK, BLUE_MID, BG, TEXT_DARK, TEXT_LIGHT, WHITE


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Классификация игровых консолей")
        self.geometry("1280x720")
        self.resizable(True, True)
        #self.configure(bg=BG)

        self._build_header()
        self._build_nav()
        self._build_content()
        self._show_home()

    def _build_header(self):
        hdr = tk.Frame(self, height=60)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)

        tk.Label(
            hdr,
            text="Система классификации игровых консолей",
            font=("Arial", 18, "bold"),
            # bg=BLUE_MID, fg=TEXT_DARK
        ).pack(side="left", padx=20, pady=10)

        separator2 = ttk.Separator(hdr, orient="horizontal")
        separator2.place(x=00, y=59, relwidth=1)  

    def _build_nav(self):
        self.nav = tk.Frame(self, width=200)
        self.nav.pack(side="left", fill="y")
        self.nav.pack_propagate(False)

        line = tk.Frame(self, width=1, bg="#cccccc")
        line.pack(side="left", fill="y")  

        self._nav_buttons = {}

        nav_items = [
            #("Редактор знаний", "editor"),
            ("Виды игровых консолей", "console_types"),
            ("Свойства", "properties"),
            ("Возможные значения", "possible_values"),
            ("Описание свойств вида", "prop_descr"),
            ("Значение для вида", "values_for_ex"),
            ("Проверка полноты", "check_for_fullness"),
            ("Определить вид", "classify"),
           # ("Главная", "home"),
        ]
        
        '''
        tk.Label(
            self.nav, text="МЕНЮ",
            font=("Segoe UI", 9), bg=BLUE_DARK, fg=TEXT_LIGHT
        ).pack(pady=(20, 5), padx=16, anchor="w")
        '''

        for label, key in nav_items:
            btn = tk.Button(
                self.nav,
                text=label,
                font=("Segoe UI", 11),
                bg="#f0f0f0", #fg=WHITE,
                activebackground="#d5cece",# activeforeground="#f9fafb",
                relief="flat", anchor="w", padx=16, pady=10,
                cursor="hand2",
                command=lambda k=key: self._navigate(k),
            )
            btn.pack(fill="x")            
            self._nav_buttons[key] = btn

            if key != 'classify':  # если не последняя кнопка
              separator = ttk.Separator(self.nav, orient="horizontal")
              separator.pack(fill="x", pady=2)            
            
            if (key == 'classify'):
              btn.place(y=610, width=200)
              separator = ttk.Separator(self.nav, orient="horizontal")
              separator.place(width=200, y=605)

        '''
        tk.Label(
            self.nav, text="БАЗА ДАННЫХ",
            font=("Segoe UI", 9), bg=BLUE_DARK, fg=TEXT_LIGHT
        ).pack(pady=(24, 5), padx=16, anchor="w")

        tk.Button(
            self.nav, text="Сбросить к начальным",
            font=("Segoe UI", 10),
            bg=BLUE_DARK, fg=TEXT_LIGHT,
            activebackground=BLUE_MID, activeforeground=WHITE,
            relief="flat", anchor="w", padx=16, pady=8,
            cursor="hand2",
            command=self._reset_db,
        ).pack(fill="x")

        tk.Button(
            self.nav, text="Очистить БД",
            font=("Segoe UI", 10),
            bg=BLUE_DARK, fg=TEXT_LIGHT,
            activebackground=BLUE_MID, activeforeground=WHITE,
            relief="flat", anchor="w", padx=16, pady=8,
            cursor="hand2",
            command=self._clear_db,
        ).pack(fill="x")
        '''

    def _navigate(self, key: str):
        for k, btn in self._nav_buttons.items():
            btn.configure(bg="#f0f0f0" if k != key else "#d5cece")
        {
         #   "home": self._show_home,
            "console_types": lambda: self._show_properties("console_types"),
            "properties": lambda: self._show_properties("properties"),
            "possible_values": lambda: self._show_properties("possible_values"),
            "prop_descr": lambda: self._show_properties("prop_descr"),
            "values_for_ex": lambda: self._show_properties("values_for_ex"),
            "check_for_fullness": lambda: self._show_properties("check_for_fullness"),
            "classify": self._show_classify,
         #   "editor": self._show_editor,
        }[key]()

    def _build_content(self):
        self.content = tk.Frame(self, bg="#f0f0f0")
        self.content.pack(side="left", fill="both", expand=True)

    def _clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()

    def _show_home(self):
        self._clear_content()
       # self._nav_buttons["home"].configure(bg=BLUE_MID)

        frame = tk.Frame(self.content)
        frame.place(relx=0.5, rely=0.45, anchor="center")

        tk.Label(
            frame, text="Добро пожаловать!",
            font=("Arial", 20, "bold"), fg=TEXT_DARK
        ).pack(pady=(8, 4))

        """
        tk.Label(
            frame,
            text="Система определяет вид древесины\nпо её физическим характеристикам",
            font=("Segoe UI", 12), bg=BG, fg=TEXT_DARK, justify="center"
        ).pack(pady=(0, 24))

        tk.Button(
            frame, text="Определить вид",
            font=("Segoe UI", 12, "bold"),
            bg=BLUE_MID, fg=WHITE,
            activebackground=BLUE_DARK, activeforeground=WHITE,
            relief="flat", padx=24, pady=10, cursor="hand2",
            command=lambda: self._navigate("classify")
        ).pack()
        """

    def _show_properties(self, key: str):
        self._clear_content()
        if (key == 'console_types'):
            from frontend.screens.console_types import ConsoleTypes
            ConsoleTypes(self.content).pack(fill="both", expand=True)
        elif (key == 'properties'):
            from frontend.screens.properties import Properties
            Properties(self.content).pack(fill="both", expand=True)
        elif (key == 'possible_values'):
            from frontend.screens.possible_values import PossibleValues
            PossibleValues(self.content).pack(fill="both", expand=True)
        elif (key == 'prop_descr'):
            from frontend.screens.prop_descr import PropertiesDescr
            PropertiesDescr(self.content).pack(fill="both", expand=True)
        elif (key == 'values_for_ex'):
            from frontend.screens.values_for_ex import ValuesForEx
            ValuesForEx(self.content).pack(fill="both", expand=True)
        elif (key == 'check_for_fullness'):
            from frontend.screens.check_for_fullness import FullnessCheck
            FullnessCheck(self.content).pack(fill="both", expand=True)   

    def _show_classify(self):
        self._clear_content()
        from frontend.screens.identify_object import InputForm
        InputForm(self.content).pack(fill="both", expand=True)

    def _show_editor(self):
        self._clear_content()
        from frontend.editor import KnowledgeEditor
        KnowledgeEditor(self.content).pack(fill="both", expand=True)

    '''
    def _reset_db(self):
        if messagebox.askyesno("Сброс БД", "Сбросить базу знаний к начальным данным?\nВсе изменения будут потеряны."):
            db_manager.reset_to_defaults()
            messagebox.showinfo("Готово", "База знаний восстановлена.")

    def _clear_db(self):
        if messagebox.askyesno("Очистка БД", "Очистить всю базу знаний?\nЭто удалит все данные без возможности восстановления."):
            db_manager.clear_db()
            messagebox.showinfo("Готово", "База знаний очищена.")
    '''

