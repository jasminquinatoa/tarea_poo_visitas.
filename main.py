# main.py
from servicios.visita_servicio import VisitaServicio
from ui.app_tkinter import AppTkinter

# Crear el servicio (gestiona la lógica CRUD)
servicio = VisitaServicio()

# Crear la interfaz y pasarle el servicio (inyección de dependencias)
app = AppTkinter(servicio)

# Ejecutar la aplicación
app.correr()