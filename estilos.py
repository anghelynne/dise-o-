"""
SISTEMA DE DISEÑO COMPLETO para toda la aplicación
"""
import tkinter as tk
from tkinter import ttk
from .colores import COLORES
from .fuentes import configurar_fuente, FUENTES  

def configurar_ventana(ventana, titulo, tamaño="600x400"):
    """Configura cualquier ventana con el diseño"""
    ventana.title(titulo)
    ventana.geometry(tamaño)
    ventana.configure(bg=COLORES["fondo"])
    return ventana

def crear_titulo(parent, texto, tamaño=16):
    """Crea título con colores y fuentes del diseño"""
    titulo = tk.Label(
        parent,
        text=texto,
        bg=COLORES["fondo"],
        fg=COLORES["texto_oscuro"]
    )
    configurar_fuente(titulo, "titulo")  
    return titulo

def crear_subtitulo(parent, texto):
    """Crea subtítulo con colores y fuentes del diseño"""
    subtitulo = tk.Label(
        parent,
        text=texto,
        bg=COLORES["fondo"],
        fg=COLORES["texto_claro"]
    )
    configurar_fuente(subtitulo, "subtitulo")  
    return subtitulo

def crear_boton(parent, texto, comando, estilo="principal", ancho=15):
    """Crea botón con colores y fuentes del diseño"""
    
    # Definir colores según el estilo
    if estilo == "principal":
        bg_color = COLORES["boton_principal"]
        fg_color = COLORES["texto_blanco"]
    elif estilo == "secundario":
        bg_color = COLORES["boton_secundario"] 
        fg_color = COLORES["texto_blanco"]
    elif estilo == "exito":
        bg_color = COLORES["boton_exito"]
        fg_color = COLORES["texto_oscuro"]
    elif estilo == "peligro":
        bg_color = COLORES["boton_peligro"]
        fg_color = COLORES["texto_blanco"]
    else:
        bg_color = COLORES["boton_principal"]
        fg_color = COLORES["texto_blanco"]
    
    boton = tk.Button(
        parent,
        text=texto,
        command=comando,
        bg=bg_color,
        fg=fg_color,
        width=ancho,
        relief="flat",
        border=0,
        cursor="hand2"
    )
    configurar_fuente(boton, "normal") 
    return boton

def crear_frame(parent, padding=20):
    """Crea frame con fondo del diseño"""
    frame = tk.Frame(parent, bg=COLORES["fondo"], padx=padding, pady=padding)
    return frame

def crear_frame_botones(parent):
    """Crea frame especial para organizar botones"""
    frame = tk.Frame(parent, bg=COLORES["fondo"])
    return frame

def configurar_treeview(tree):
    """Configura tabla (Treeview) con colores del diseño"""
    estilo = ttk.Style()
    estilo.configure("Treeview.Heading", 
                    background=COLORES["azul_medio"],
                    foreground=COLORES["texto_blanco"])
    
    # Aplicar fuente a los encabezados
    estilo.configure("Treeview.Heading", font=FUENTES["normal_negrita"])
    estilo.configure("Treeview", font=FUENTES["pequeno"])
    
    return tree