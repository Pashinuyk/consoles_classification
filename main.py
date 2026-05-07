import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from backend.database import init_db
from frontend.main_window import MainWindow

# -- ВОССТАНОВЛЕНИЕ БАЗЫ ДАННЫХ
#from backend import db_manager
#db_manager.reset_to_defaults()

# --- ОБУЧЕНИЕ МОДЕЛИ
#from backend.train_model import train
#train()

if __name__ == "__main__":
    init_db()
    app = MainWindow()
    app.mainloop()
