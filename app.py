# 🔴 CAMBIOS IMPORTANTES:
# 1. Se agregó selección de membresía (semanal, mensual, anual)
# 2. Se guarda: membresía, fecha y método de pago
# 3. Se creó módulo "Control de pagos" que muestra los clientes
# 4. Se prepararon estructuras para reportes (algunos quedan como base)

import tkinter as tk
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import os
from datetime import datetime

#Ruta para guardar en el archivo tipo texto los datos de los clientes registrados
RUTA = os.path.join(os.path.dirname(__file__), "clientes.txt")
#Ruta para que el programa sepa donde encontrar el logo de el software
RUTA_LOGO = os.path.join(os.path.dirname(__file__), "LogoSistem", "logo.png")
#Ruta para el logo de productos
RUTA_PRODUCTOS = os.path.join(os.path.dirname(__file__), "LogoSistem", "productos.png")
#Ruta para guardar productos
RUTA_PRODUCTOS_TXT = os.path.join(os.path.dirname(__file__), "productos.txt")
#Ruta para imagen monito de cerrar sesion en losperfiles
RUTA_LOGOUT = os.path.join(os.path.dirname(__file__), "imagenes", "logout.png")

# ---------------- FUNCIONES GENERALES ----------------

def limpiar_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()


def mostrar_perfil(menu, usuario_actual):
    frame_top = tk.Frame(menu)
    frame_top.pack(anchor="nw", pady=10, padx=10)

    try:
        ruta_imagen = os.path.join(os.path.dirname(__file__), "imagenes", f"{usuario_actual}.png")
        img = Image.open(ruta_imagen)
        img = img.resize((70, 70), Image.LANCZOS)
        foto = ImageTk.PhotoImage(img)

        lbl_img = tk.Label(frame_top, image=foto)
        lbl_img.image = foto
        lbl_img.pack(side="left", padx=5)

    except:
        lbl_img = tk.Label(frame_top, text="Sin foto", width=10, height=5)
        lbl_img.pack(side="left", padx=5)

    lbl_bienvenida = tk.Label(
        frame_top,
        text=f"Bienvenido {usuario_actual}",
        font=("Arial", 14, "bold")
    )
    lbl_bienvenida.pack(side="left", padx=10)

    


def on_entry_click(event, entry, texto):
    if entry.get() == texto:
        entry.delete(0, tk.END)
        entry.config(fg="black")


def on_focusout(event, entry, texto):
    if entry.get() == "":
        entry.insert(0, texto)
        entry.config(fg="grey")


def on_entry_click_pass(event):
    if contrasena.get() == "Contraseña":
        contrasena.delete(0, tk.END)
        contrasena.config(fg="black", show="*")


def on_focusout_pass(event):
    if contrasena.get() == "":
        contrasena.insert(0, "Contraseña")
        contrasena.config(fg="grey", show="")


# ---------------- LOGIN ----------------

def validar_login():
    user = usuario.get()
    password = contrasena.get()

    if user in ["ismael", "cotorros"] and password in ["12345678", "87654321"]:
        limpiar_frame(ventana)   # 👈 en vez de destroy
        abrir_menu(ventana, user)  # 👈 pasamos la misma ventana
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")


def mostrar_login():
    global usuario, contrasena

    limpiar_frame(ventana)

    ventana.title("Inicia sesión")
    ventana.state("zoomed")

    # 🔴 Frame centrado tipo tarjeta
    frame_centro = tk.Frame(ventana)
    frame_centro.place(relx=0.5, rely=0.5, anchor="center")

    # 🔴 USUARIO
    usuario = tk.Entry(frame_centro, fg="grey", width=25, font=("Arial", 12))
    usuario.insert(0, "Usuario")
    usuario.pack(pady=0)
    usuario.bind("<FocusIn>", lambda e: on_entry_click(e, usuario, "Usuario"))
    usuario.bind("<FocusOut>", lambda e: on_focusout(e, usuario, "Usuario"))

    # 🔴 CONTRASEÑA
    contrasena = tk.Entry(frame_centro, fg="grey", width=25, font=("Arial", 12))
    contrasena.insert(0, "Contraseña")
    contrasena.pack(pady=0)
    contrasena.bind("<FocusIn>", on_entry_click_pass)
    contrasena.bind("<FocusOut>", on_focusout_pass)

    tk.Button(frame_centro, text="Login", command=validar_login).pack(pady=10)


# ---------------- MENU PRINCIPAL ----------------

def abrir_menu(menu, usuario_actual):
    menu.state("zoomed")
    menu.title("Menú principal")

    # ---------------- CABECERA ----------------
    header = tk.Frame(menu, bg="#2c3e50", height=120)
    header.pack(fill="x")
    header.pack_propagate(False)

    #Logo (izquierda)
    frame_logo = tk.Frame(header, bg="#2c3e50")
    frame_logo.pack(side="left", padx=10)

    if os.path.exists(RUTA_LOGO):
        img = Image.open(RUTA_LOGO)
        img = img.resize((60, 60), Image.LANCZOS)
        logo_img = ImageTk.PhotoImage(img)

        lbl_logo = tk.Label(frame_logo, image=logo_img, bg="#2c3e50")
        lbl_logo.image = logo_img
        lbl_logo.pack()
    else:
        lbl_logo = tk.Label(frame_logo, text="", width=8, height=4, bg="#2c3e50")
        lbl_logo.pack()

    # Título (derecha del logo)
    frame_titulo = tk.Frame(header, bg="#2c3e50")
    frame_titulo.pack(side="left", padx=20)

    lbl_titulo = tk.Label(
    frame_titulo,
    text="Inventarios ilicaf",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#2c3e50"
    )
    lbl_titulo.pack()

    mostrar_perfil(menu, usuario_actual)

        # -------- BOTON CERRAR SESION --------
    frame_logout = tk.Frame(header, bg="#2c3e50")
    frame_logout.pack(side="right", padx=20)

    try:
        img_logout = Image.open(RUTA_LOGOUT)
        img_logout = img_logout.resize((40, 40), Image.LANCZOS)
        icono_logout = ImageTk.PhotoImage(img_logout)

        btn_logout = tk.Button(
            frame_logout,
            image=icono_logout,
            text="Cerrar sesión",
            compound="top",
            bg="#2c3e50",
            fg="white",
            border=0,
            command=lambda: cerrar_sesion(menu)
        )
        btn_logout.image = icono_logout
        btn_logout.pack()

    except:
        btn_logout = tk.Button(
            frame_logout,
            text="Cerrar sesión",
            command=lambda: cerrar_sesion(menu)
        )
        btn_logout.pack()

    contenedor = tk.Frame(menu)
    contenedor.pack(fill="both", expand=True)

    def mostrar_menu():
        limpiar_frame(contenedor)

        # -------- FRAME PRINCIPAL PARA BOTONES (HORIZONTAL) --------
        frame_botones = tk.Frame(contenedor)
        frame_botones.pack(pady=30)

        # -------- CONFIGURACION COMUN --------
        ancho = 120
        alto = 120

        # -------- BOTON REGISTRAR CLIENTE --------
        btn_registrar = tk.Button(
        frame_botones,
        text="Registrar cliente",
        width=16,
        height=3,
        compound="top",
        command=lambda: registrar_cliente(contenedor, mostrar_menu)
    )
        btn_registrar.grid(row=0, column=0, padx=15)

        # -------- BOTON CONTROL DE PAGOS --------
        btn_pagos = tk.Button(
        frame_botones,
        text="Control de pagos",
        width=16,
        height=3,
        compound="top",
        command=lambda: control_pagos(contenedor, mostrar_menu)
    )
        btn_pagos.grid(row=0, column=1, padx=15)

    # -------- BOTON REPORTES --------
        btn_reportes = tk.Button(
        frame_botones,
        text="Reportes",
        width=16,
        height=3,
        compound="top",
        command=lambda: reportes(contenedor, mostrar_menu)
    )
        btn_reportes.grid(row=0, column=2, padx=15)

        # -------- BOTON PRODUCTOS --------
        btn_productos = tk.Button(
            frame_botones,
         text="Productos",
         width=16,
         height=3,
         compound="top",
         command=lambda: productos(contenedor, mostrar_menu)
        )

        btn_productos.grid(row=0, column=3, padx=15)

    mostrar_menu()


# ---------------- REGISTRO ----------------

def registrar_cliente(frame, volver):
    limpiar_frame(frame)

    entry_nombre = tk.Entry(frame, fg="grey")
    entry_nombre.insert(0, "Nombre")
    entry_nombre.pack()
    entry_nombre.bind("<FocusIn>", lambda e: on_entry_click(e, entry_nombre, "Nombre"))
    entry_nombre.bind("<FocusOut>", lambda e: on_focusout(e, entry_nombre, "Nombre"))

    entry_tel = tk.Entry(frame, fg="grey")
    entry_tel.insert(0, "Teléfono")
    entry_tel.pack()
    entry_tel.bind("<FocusIn>", lambda e: on_entry_click(e, entry_tel, "Teléfono"))
    entry_tel.bind("<FocusOut>", lambda e: on_focusout(e, entry_tel, "Teléfono"))

    combo_sexo = ttk.Combobox(frame, values=["Hombre", "Mujer", "Otro"], state="readonly")
    combo_sexo.set("Seleccione sexo")
    combo_sexo.pack()

    entry_edad = tk.Entry(frame, fg="grey")
    entry_edad.insert(0, "Edad")
    entry_edad.pack()
    entry_edad.bind("<FocusIn>", lambda e: on_entry_click(e, entry_edad, "Edad"))
    entry_edad.bind("<FocusOut>", lambda e: on_focusout(e, entry_edad, "Edad"))

    combo_membresia = ttk.Combobox(frame, values=["Semanal", "Mensual", "Anual","Solo dia"], state="readonly")
    combo_membresia.set("Seleccione membresía")
    combo_membresia.pack()

    combo_pago = ttk.Combobox(frame, values=["Efectivo", "Tarjeta"], state="readonly")
    combo_pago.set("Método de pago")
    combo_pago.pack()

    def guardar():
        nombre = entry_nombre.get()
        tel = entry_tel.get()
        sexo = combo_sexo.get()
        edad = entry_edad.get()
        membresia = combo_membresia.get()
        pago = combo_pago.get()

        if (nombre == "Nombre" or tel == "Teléfono" or edad == "Edad" or
            sexo == "Seleccione sexo" or membresia == "Seleccione membresía" or pago == "Método de pago"):
            messagebox.showerror("Error", "Completa todos los campos")
            return

        try:
            edad = int(edad)
        except:
            messagebox.showerror("Error", "Edad inválida")
            return

        fecha = datetime.now().strftime("%Y-%m-%d")
        precios = {"Semanal": 200, "Mensual": 500, "Anual": 4000, "Solo dia": 40}
        monto = precios[membresia]

        with open(RUTA, "a", encoding="utf-8") as f:
            f.write(f"{nombre},{tel},{sexo},{edad},{membresia},{pago},{fecha},{monto}\n")

        messagebox.showinfo("OK", "Guardado")
        volver()
    
    tk.Button(frame, text="Clientes actuales", command=lambda: ver_clientes(frame, volver)).pack(pady=5)
    tk.Button(frame, text="Guardar", command=guardar).pack()
    tk.Button(frame, text="Regresar", command=volver).pack(pady=5)

#Funcion para poder ver los clientes actuales en el boton clientes actuales.
def ver_clientes(frame, volver):
    limpiar_frame(frame)

    columnas = ("nombre", "telefono", "sexo", "edad", "membresia", "pago", "fecha", "monto")
    tabla = ttk.Treeview(frame, columns=columnas, show="headings")

    for col in columnas:
        tabla.heading(col, text=col.capitalize())

    tabla.pack(fill="both", expand=True)

    datos_clientes = []

    if os.path.exists(RUTA):
        with open(RUTA, "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split(",")
                if len(datos) >= 8:
                    datos_clientes.append(datos)
                    tabla.insert("", tk.END, values=datos)

    # 🔴 FUNCION EDITAR
    def editar_cliente():
        seleccion = tabla.selection()

        if not seleccion:
            messagebox.showerror("Error", "Selecciona un cliente")
            return

        item = tabla.item(seleccion)
        valores = item["values"]

        abrir_edicion(frame, volver, valores, datos_clientes)

    tk.Button(frame, text="Editar cliente", command=editar_cliente).pack(pady=5)
    tk.Button(frame, text="Regresar", command=volver).pack(pady=5)

# Funcion para editar los datos de los clientes actuales existentes.
def abrir_edicion(frame, volver, datos_cliente, lista_clientes):
    limpiar_frame(frame)

    entry_nombre = tk.Entry(frame)
    entry_nombre.insert(0, datos_cliente[0])
    entry_nombre.pack()

    entry_tel = tk.Entry(frame)
    entry_tel.insert(0, datos_cliente[1])
    entry_tel.pack()

    entry_sexo = tk.Entry(frame)
    entry_sexo.insert(0, datos_cliente[2])
    entry_sexo.pack()

    entry_edad = tk.Entry(frame)
    entry_edad.insert(0, datos_cliente[3])
    entry_edad.pack()

    entry_membresia = tk.Entry(frame)
    entry_membresia.insert(0, datos_cliente[4])
    entry_membresia.pack()

    entry_pago = tk.Entry(frame)
    entry_pago.insert(0, datos_cliente[5])
    entry_pago.pack()

    def guardar_cambios():
        nuevo = [
            entry_nombre.get(),
            entry_tel.get(),
            entry_sexo.get(),
            entry_edad.get(),
            entry_membresia.get(),
            entry_pago.get(),
            datos_cliente[6],  # fecha original
            datos_cliente[7]   # monto original
        ]

        # 🔴 REEMPLAZAR EN LISTA
        for i in range(len(lista_clientes)):
            if lista_clientes[i] == datos_cliente:
                lista_clientes[i] = nuevo
                break

        # 🔴 REESCRIBIR ARCHIVO
        with open(RUTA, "w", encoding="utf-8") as f:
            for cliente in lista_clientes:
                f.write(",".join(map(str, cliente)) + "\n")

        messagebox.showinfo("OK", "Cliente actualizado")
        ver_clientes(frame, volver)

    tk.Button(frame, text="Guardar cambios", command=guardar_cambios).pack(pady=5)
    tk.Button(frame, text="Cancelar", command=lambda: ver_clientes(frame, volver)).pack(pady=5)
   

# ---------------- CONTROL PAGOS ----------------

def control_pagos(frame, volver):
    limpiar_frame(frame)

    columnas = ("nombre", "telefono", "sexo", "edad", "membresia", "pago", "fecha", "monto")
    tabla = ttk.Treeview(frame, columns=columnas, show="headings")

    for col in columnas:
        tabla.heading(col, text=col.capitalize())

    tabla.pack(fill="both", expand=True)

    total = 0

    if os.path.exists(RUTA):
        with open(RUTA, "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split(",")
                if len(datos) >= 8:
                    tabla.insert("", tk.END, values=datos)
                    total += int(datos[7])

    tk.Label(frame, text=f"TOTAL: ${total}", font=("Arial", 12, "bold")).pack()

    tk.Button(frame, text="Regresar", command=volver).pack(pady=5)


# ---------------- REPORTES ----------------

def reportes(frame, volver):
    limpiar_frame(frame)

    texto = tk.Text(frame)
    texto.pack()

    texto.insert(tk.END, "Reportes en construcción...\n")

    tk.Button(frame, text="Regresar", command=volver).pack(pady=5)


# ---------------- PRODUCTOS ----------------

def productos(frame, volver):
    limpiar_frame(frame)

    # ---------------- SUBMENU PRODUCTOS ----------------
    frame_botones = tk.Frame(frame)
    frame_botones.pack(pady=20)

    # -------- BOTON AGREGAR PRODUCTO --------
    tk.Button(
        frame_botones,
        text="Agregar producto",
        width=20,
        command=lambda: agregar_producto(frame, volver)
    ).grid(row=0, column=0, padx=10)

    # -------- BOTON INVENTARIO --------
    tk.Button(
        frame_botones,
        text="Inventario",
        width=20,
        command=lambda: ver_inventario(frame, volver)
    ).grid(row=0, column=1, padx=10)

    # -------- BOTON ENTRADAS Y SALIDAS --------
    tk.Button(
        frame_botones,
        text="Entradas / Salidas",
        width=20,
        command=lambda: ver_movimientos(frame, volver)
    ).grid(row=0, column=2, padx=10)

    tk.Button(frame, text="Regresar", command=volver).pack(pady=10)

    # ---------------- AGREGAR PRODUCTO ----------------
def agregar_producto(frame, volver):
    limpiar_frame(frame)

    # Campos de entrada
    # ID PRODUCTO
    entry_id = tk.Entry(frame, fg="grey")
    entry_id.insert(0, "ID Producto")
    entry_id.pack()
    entry_id.bind("<FocusIn>", lambda e: on_entry_click(e, entry_id, "ID Producto"))
    entry_id.bind("<FocusOut>", lambda e: on_focusout(e, entry_id, "ID Producto"))

    # NOMBRE
    entry_nombre = tk.Entry(frame, fg="grey")
    entry_nombre.insert(0, "Nombre")
    entry_nombre.pack()
    entry_nombre.bind("<FocusIn>", lambda e: on_entry_click(e, entry_nombre, "Nombre"))
    entry_nombre.bind("<FocusOut>", lambda e: on_focusout(e, entry_nombre, "Nombre"))

    # CANTIDAD
    entry_cantidad = tk.Entry(frame, fg="grey")
    entry_cantidad.insert(0, "Cantidad")
    entry_cantidad.pack()
    entry_cantidad.bind("<FocusIn>", lambda e: on_entry_click(e, entry_cantidad, "Cantidad"))
    entry_cantidad.bind("<FocusOut>", lambda e: on_focusout(e, entry_cantidad, "Cantidad"))

    # PRECIO
    entry_precio = tk.Entry(frame, fg="grey")
    entry_precio.insert(0, "Precio unitario")
    entry_precio.pack()
    entry_precio.bind("<FocusIn>", lambda e: on_entry_click(e, entry_precio, "Precio unitario"))
    entry_precio.bind("<FocusOut>", lambda e: on_focusout(e, entry_precio, "Precio unitario"))


    def guardar_producto():
        id_prod = entry_id.get()
        nombre = entry_nombre.get()
        cantidad = entry_cantidad.get()
        precio = entry_precio.get()  # 🔴 CAPTURAMOS PRECIO

        if id_prod == "" or nombre == "" or cantidad == "" or precio == "":
            messagebox.showerror("Error", "Completa todos los campos")
            return

        try:
            cantidad = int(cantidad)
            precio = float(precio)  # 🔴 VALIDAMOS PRECIO COMO NUMERO
        except:
            messagebox.showerror("Error", "Cantidad o precio inválido")
            return

        fecha = datetime.now().strftime("%Y-%m-%d")
        #Guardamos automaticamente   
        # 🔴 CAMBIO IMPORTANTE:
        # Ahora guardamos también el precio unitario
        with open(RUTA_PRODUCTOS_TXT, "a", encoding="utf-8") as f:
            f.write(f"{id_prod},{nombre},{cantidad},{precio},ENTRADA,{fecha}\n")

        messagebox.showinfo("OK", "Producto agregado")
        productos(frame, volver)

    tk.Button(frame, text="Guardar", command=guardar_producto).pack()
    tk.Button(frame, text="Regresar", command=lambda: productos(frame, volver)).pack(pady=5)

    # ---------------- INVENTARIO ----------------
def ver_inventario(frame, volver):
    limpiar_frame(frame)

    # 🔴 NUEVA COLUMNA PRECIO
    columnas = ("id", "nombre", "cantidad", "precio")
    tabla = ttk.Treeview(frame, columns=columnas, show="headings")

    for col in columnas:
        tabla.heading(col, text=col.capitalize())

    tabla.pack(fill="both", expand=True)

    inventario = {}

    if os.path.exists(RUTA_PRODUCTOS_TXT):
        with open(RUTA_PRODUCTOS_TXT, "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split(",")

                # 🔴 AHORA SON 6 DATOS
                if len(datos) == 6:
                    id_prod, nombre, cantidad, precio, tipo, fecha = datos
                    cantidad = int(cantidad)
                    precio = float(precio)

                    if id_prod not in inventario:
                        # 🔴 GUARDAMOS PRECIO
                        inventario[id_prod] = {
                            "nombre": nombre,
                            "cantidad": 0,
                            "precio": precio
                        }

                    if tipo == "ENTRADA":
                        inventario[id_prod]["cantidad"] += cantidad
                    else:
                        inventario[id_prod]["cantidad"] -= cantidad

    # 🔴 MOSTRAMOS TAMBIÉN PRECIO
    for id_prod, datos in inventario.items():
        tabla.insert("", tk.END, values=(
            id_prod,
            datos["nombre"],
            datos["cantidad"],
            datos["precio"]
        ))

    tk.Button(frame, text="Regresar", command=lambda: productos(frame, volver)).pack(pady=5)

    # ---------------- ENTRADAS Y SALIDAS ----------------
def ver_movimientos(frame, volver):
    limpiar_frame(frame)

    # 🔴 NUEVA COLUMNA PRECIO
    columnas = ("id", "nombre", "cantidad", "precio", "tipo", "fecha")
    tabla = ttk.Treeview(frame, columns=columnas, show="headings")

    for col in columnas:
        tabla.heading(col, text=col.capitalize())

    tabla.pack(fill="both", expand=True)

    if os.path.exists(RUTA_PRODUCTOS_TXT):
        with open(RUTA_PRODUCTOS_TXT, "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split(",")

                # 🔴 AHORA SON 6 DATOS
                if len(datos) == 6:
                    tabla.insert("", tk.END, values=datos)

    tk.Button(frame, text="Regresar", command=lambda: productos(frame, volver)).pack(pady=5)

# ---------------- MAIN ----------------

def cerrar_sesion(menu):
    limpiar_frame(menu)
    mostrar_login()

ventana = tk.Tk()
ventana.state("zoomed")

mostrar_login()

ventana.mainloop()