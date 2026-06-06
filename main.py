from database.init_db import init_db
from views.main_view import MainView

# initialise la base de données
init_db()

# lance l'application
app = MainView()
app.mainloop()