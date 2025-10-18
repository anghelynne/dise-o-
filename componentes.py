"""
COMPONENTES REUTILIZABLES para el diseño
"""
import tkinter as tk
from tkinter import ttk
from .colores import COLORES

def crear_frame_con_titulo(parent, titulo, padding=15):
    """Crea un frame con título y borde"""
    frame = tk.LabelFrame(
        parent,
        text=f"  {titulo}  ",
        bg=COLORES["fondo"],
        fg=COLORES["texto_oscuro"],
        font=("Arial", 10, "bold"),
        relief="raised",
        borderwidth=1,
        padx=padding,
        pady=padding
    )
    return frame

def crear_boton_icono(parent, texto, comando, estilo="principal", ancho=15):
    """Crea botones con íconos y colores"""
    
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
        font=("Arial", 10),
        width=ancho,
        relief="flat",
        border=0,
        cursor="hand2"
    )
    return boton

def crear_separador(parent):
    """Crea una línea separadora"""
    separador = ttk.Separator(parent, orient='horizontal')
    return separador