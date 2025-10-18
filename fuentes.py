"""
CONFIGURACIÓN DE FUENTES para toda la aplicación
"""
FUENTES = {
    "titulo": ("Century Gothic", 16, "bold"),
    "subtitulo": ("Century Gothic", 12),
    "normal": ("Century Gothic", 10),
    "normal_negrita": ("Century Gothic", 10, "bold"),
    "pequeno": ("Century Gothic", 9),
}

def configurar_fuente(widget, tipo="normal"):
    """Aplica la fuente Century Gothic a cualquier widget"""
    fuente_config = FUENTES.get(tipo, FUENTES["normal"])
    try:
        widget.config(font=fuente_config)
    except:
    
        pass