from tkinter import Tk
from interfaz import AppCRUD

if __name__ == "__main__":
    root = Tk()
    app = AppCRUD(root) # Instanciamos nuestra clase
    root.mainloop()