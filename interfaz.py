from tkinter import *
import funciones_crud

class AppCRUD:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Usuarios")
        
        # Variables de control
        self.id = StringVar()
        self.nombre = StringVar()
        self.apellido = StringVar()
        self.password = StringVar()
        self.direccion = StringVar()

        # Configuración de Menús y Widgets
        self.crear_widgets()
        self.crear_menus()

    def crear_widgets(self):
        self.mi_frame = Frame(self.root)
        self.mi_frame.pack()

        # Labels y Entrys (Resumido para el ejemplo)
        Label(self.mi_frame, text="ID:").grid(row=0, column=0, sticky="e", padx=10, pady=10)
        Entry(self.mi_frame, textvariable=self.id).grid(row=0, column=1, padx=10, pady=10)

        Label(self.mi_frame, text="NOMBRE:").grid(row=1, column=0, sticky="e", padx=10, pady=10)
        Entry(self.mi_frame, textvariable=self.nombre).grid(row=1, column=1, padx=10, pady=10)

        Label(self.mi_frame, text="PASSWORD:").grid(row=2, column=0, sticky="e", padx=10, pady=10)
        Entry(self.mi_frame, textvariable=self.password,show="*").grid(row=2, column=1, padx=10, pady=10)
        
        Label(self.mi_frame, text="APELLIDO:").grid(row=3, column=0, sticky="e", padx=10, pady=10)
        Entry(self.mi_frame, textvariable=self.apellido).grid(row=3, column=1, padx=10, pady=10)
        
        Label(self.mi_frame, text="DIRECCION:").grid(row=4, column=0, sticky="e", padx=10, pady=10)
        Entry(self.mi_frame, textvariable=self.direccion).grid(row=4, column=1, padx=10, pady=10)

        # ... (Agrega el resto de tus campos aquí siguiendo este patrón)
        Label(self.mi_frame, text="COMENTARIO:").grid(row=5, column=0, sticky="e", padx=10, pady=10)
        self.texto_comentario = Text(self.mi_frame, width=16, height=5)
        self.texto_comentario.grid(row=5, column=1, padx=10, pady=10)
        scrollvert=Scrollbar(self.mi_frame,command=self.texto_comentario.yview)
        scrollvert.grid(row=5,column=2,sticky="nsew")

    def crear_menus(self):
        barra_menu = Menu(self.root)
        self.root.config(menu=barra_menu)

        crud_menu = Menu(barra_menu, tearoff=0)
        crud_menu.add_command(label="Crear", command=lambda: funciones_crud.crear(
            self.nombre.get(), self.password.get(), self.apellido.get(), 
            self.direccion.get(), self.texto_comentario.get("1.0", END)))
        
        crud_menu.add_command(label="Leer", command=lambda: funciones_crud.leer(
            self.id.get(), self.nombre, self.password, self.apellido, 
            self.direccion, self.texto_comentario))
        
        # Botón para limpiar campos (Muy útil)
        borrar_menu = Menu(barra_menu, tearoff=0)
        borrar_menu.add_command(label="Borrar Campos", command=self.limpiar_campos)

        barra_menu.add_cascade(label="CRUD", menu=crud_menu)
        barra_menu.add_cascade(label="Borrar", menu=borrar_menu)

    def limpiar_campos(self):
        self.id.set("")
        self.nombre.set("")
        self.apellido.set("")
        self.password.set("")
        self.direccion.set("")
        self.texto_comentario.delete("1.0", END)