from tkinter import*
from tkinter import messagebox
import sqlite3
import funciones_crud

#-----------CREAMOS LA INTERFAZ ES  UN MENU 
root= Tk()
barra_menu=Menu(root)
root.config(menu=barra_menu,width=300,height=300)
#----COMIENZO DE LOS CAMPOS------

mi_frame=Frame(root)
mi_frame.pack()

nombre=StringVar()
id=StringVar()
apellido=StringVar()
password=StringVar()
direccion=StringVar()

cuadro_id=Entry(mi_frame,textvariable=id)
cuadro_id.grid(row=0,column=1,padx=10,pady=10)

cuadro_nombre=Entry(mi_frame,textvariable=nombre)
cuadro_nombre.grid(row=1,column=1,padx=10,pady=10)

cuadro_password=Entry(mi_frame,textvariable=password,show="*")
cuadro_password.grid(row=2,column=1,padx=10,pady=10)

cuadro_apellido=Entry(mi_frame,textvariable=apellido)
cuadro_apellido.grid(row=3,column=1,padx=10,pady=10)

cuadro_direccion=Entry(mi_frame,textvariable=direccion)
cuadro_direccion.grid(row=4,column=1,padx=10,pady=10)

texto_comentario=Text(mi_frame,width=16,height=5)
texto_comentario.grid(row=5,column=1,padx=10,pady=10)
scroll_vert=Scrollbar(mi_frame,command=texto_comentario.yview)
scroll_vert.grid(row=5,column=2,sticky="nsew")

texto_comentario.config(yscrollcommand=scroll_vert.set)

#---CONTENIDO DEL MENU(AUN NO SE AGREGA)
ddbb_menu=Menu(barra_menu,tearoff=0)
ddbb_menu.add_command(label="Conectar",command=funciones_crud.coneccion_db)
ddbb_menu.add_command(label="Salir")

crud_menu=Menu(barra_menu,tearoff=0)
crud_menu.add_command(label="Crear",command=lambda:funciones_crud.crear(nombre.get(),password.get(),direccion.get(),apellido.get(),texto_comentario.get("1.0",END)))
crud_menu.add_command(label="Leer",command=lambda:funciones_crud.leer(id.get(),nombre,password,apellido,direccion,texto_comentario))
crud_menu.add_command(label="Actualizar",command=lambda:funciones_crud.actualizar(id.get(),nombre.get(),password.get(),apellido.get(),texto_comentario.get("1.0",END)))
crud_menu.add_command(label="Borrar",command=lambda:funciones_crud.borrar(id.get()))

borrar_menu=Menu(barra_menu,tearoff=0)
borrar_menu.add_command(label="Borrar Campos")

ayuda_menu=Menu(barra_menu,tearoff=0)
ayuda_menu.add_command(label="Licencia")
ayuda_menu.add_command(label="Acerca de ...")

#--------AGREGAMOS EL CONTENIDO AL MENU 

barra_menu.add_cascade(label="BBDD",menu=ddbb_menu)
barra_menu.add_cascade(label="CRUD",menu=crud_menu)
barra_menu.add_cascade(label="Borrar",menu=borrar_menu)
barra_menu.add_cascade(label="ayuda",menu=ayuda_menu)


#root.mainloop()

#-------AHORA CREAMOS LOS LABEL

id_label=Label(mi_frame,text="ID:")
id_label.grid(row=0,column=0,sticky="e",padx=10,pady=10)

nombre_label=Label(mi_frame,text="NOMBRE:")
nombre_label.grid(row=1,column=0,sticky="e",padx=10,pady=10)

password_label=Label(mi_frame,text="PASSWORD:")
password_label.grid(row=2,column=0,sticky="e",padx=10,pady=10)

apellido_label=Label(mi_frame,text="APELLIDO:")
apellido_label.grid(row=3,column=0,sticky="e",padx=10,pady=10)

direccion_label=Label(mi_frame,text="DIRECCION:")
direccion_label.grid(row=4,column=0,sticky="e",padx=10,pady=10)

comentario_label=Label(mi_frame,text="COMENTARIO:")
comentario_label.grid(row=5,column=0,sticky="e",padx=10,pady=10)

root.mainloop()



