import sqlite3
from tkinter import messagebox
#------CONECCION CON LA BASE DE DATOS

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
    try:   
        miconeccion=sqlite3.connect("usuarios.db")
        mi_cursor=miconeccion.cursor()

        mi_cursor.execute("""
            INSERT INTO DATOS_USUARIOS
            VALUES(NULL,?,?,?,?,?)
        """,(nombre,password,apellido,direccion,comentario))

        miconeccion.commit()
        messagebox.showinfo("BBDD","Registro creado")

    except sqlite3.Error as e:
        messagebox.showerror("ERROR",f"No se pudo crear el registro: {e}")

    finally:
        if miconeccion:
            miconeccion.close()

def leer(id_buscado, var_nombre, var_pass, var_apellido, var_dir, txt_comentario):
    try:
        mi_coneccion = sqlite3.connect("usuarios.db")
        mi_cursor = mi_coneccion.cursor()

        mi_cursor.execute("SELECT * FROM DATOS_USUARIOS WHERE ID=?", (id_buscado,))
        usuario = mi_cursor.fetchone() # Trae la primera fila encontrada

        if usuario:
            # usuario[0] es el ID, empezamos desde el 1
            var_nombre.set(usuario[1])
            var_pass.set(usuario[2])
            var_apellido.set(usuario[3])
            var_dir.set(usuario[4])
            
            # Para el widget Text, primero borramos lo que haya y luego insertamos
            txt_comentario.delete("1.0", "end")
            txt_comentario.insert("1.0", usuario[5])
            
            # No hacemos commit porque solo estamos leyendo (SELECT)
        else:
            messagebox.showwarning("BBDD", "El ID no existe")

    except sqlite3.Error as e:
        messagebox.showerror("BBDD", f"Error al leer: {e}")
    finally:
        mi_coneccion.close()

def actualizar(id,nombre,password,apellido,direccion,comentario):
    mi_conexion = sqlite3.connect("usuarios.db")
    mi_cursor = mi_conexion.cursor()

    mi_cursor.execute("""
        UPDATE DATOS_USUARIOS SET
        NOMBRE_USUARIO=?,
        PASSWORD=?,
        APELLIDO=?,
        DIRECCION=?,
        COMENTARIO=?
        WHERE ID=?
    """,(nombre,password,apellido,direccion,comentario,id))

    mi_conexion.commit()
    mi_conexion.close()

    messagebox.showinfo("BBDD","Registro actualizado")

def borrar(id):
    mi_coneccion=sqlite3.connect("usuarios.db")
    mi_cursor=mi_coneccion.cursor()

    mi_cursor.execute("DELETE FROM DATOS_USUARIOS WHERE ID=?",(id,))

    mi_coneccion.commit()
    mi_coneccion.close()

    messagebox.showinfo("BBDD","Registro eliminado.")

