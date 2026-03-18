# modelos/visitante.py

class Visitante:
    """
    Clase que representa un visitante en la oficina.
    
    Atributos:
    - cedula: Identificador único del visitante
    - nombre: Nombre completo del visitante
    - motivo: Motivo de la visita
    """

    def __init__(self, cedula, nombre, motivo):
        # Guardamos la cédula del visitante
        self.cedula = cedula
        # Guardamos el nombre completo del visitante
        self.nombre = nombre
        # Guardamos el motivo de la visita
        self.motivo = motivo
    # GETTERS
    def get_cedula(self):
        return self.cedula

    def get_nombre(self):
        return self.nombre

    def get_motivo(self):
        return self.motivo