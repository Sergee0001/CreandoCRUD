import sqlite3
from tkinter import messagebox

def coneccion_db() :
    mi_coneccion=sqlite3.connect("usuarios.db")
    mi_cursor=mi_coneccion.cursor()
    
    mi_cursor.execute("""
        CREATE TABLE IF NOT EXISTS DATOS_USUARIOS(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        NOMBRE_USUARIO VARCHAR(50),
        PASSWORD VARCHAR (50),
        DIRECCION VARCHAR(50),
        APELLIDO VARCHAR(50),
        COMENTARIO VARCHAR(100)
        )
    """)
    mi_coneccion.commit()
    mi_coneccion.close()

    messagebox.showinfo("BBDD","Base de datos creada correctamente.")

#-----FUNCIONES PARA EL MENU

def crear(nombre,password,apellido,direccion,comentario):
    miconeccion=sqlite3.connect("usuarios.db")
    mi_cursor=miconeccion.cursor()

    mi_cursor.execute("""
        INSERT INTO DATOS_USUARIOS
        VALUES(NULL,?,?,?,?,?)
    """,(nombre,password,apellido,direccion,comentario))

    miconeccion.commit()
    miconeccion.close()

    messagebox.showinfo("BBDD","Registro creado")


def leer(id):
    mi_coneccion=sqlite3.connect("usuarios.db")
    mi_cursor=mi_coneccion.cursor()

    mi_cursor.execute("SELECT* FROM DATOS_USUARIOS WHERE ID =?",(id,))

    datos=mi_cursor.fetchone()
#fetchone devuelve una fila / hacerlo tambien de una manera mas manual 
    mi_coneccion.close()
    return datos

def borrar(id):
    mi_coneccion=sqlite3.connect("usuarios.db")
    mi_cursor=mi_coneccion.cursor()

    mi_cursor.execute("DELETE FROM DATOS_USUARIOS WHERE ID=?",(id,))

    mi_coneccion.commit()
    mi_coneccion.close()

    messagebox.showinfo("BBDD","Registro eliminado.")

