# servicios/visita_servicio.py
from modelos.visitante import Visitante

class VisitaServicio:
    """
    Clase que maneja la lógica CRUD de visitantes.
    
    Esta clase mantiene internamente una lista de objetos Visitante y
    proporciona métodos para registrar, eliminar y listar visitantes.
    """

    def __init__(self):
        # Lista interna que guarda todos los visitantes registrados
        self._visitantes = []

    def registrar_visitante(self, cedula, nombre, motivo):
        """
        Registra un nuevo visitante si la cédula no está repetida.
        Retorna True si se registra correctamente, False si la cédula ya existe.
        """
        # Verificar si la cédula ya está registrada
        for v in self._visitantes:
            if v.cedula == cedula:
                return False  # No se permite cédula repetida

        # Crear un nuevo objeto Visitante y agregarlo a la lista
        visitante = Visitante(cedula, nombre, motivo)
        self._visitantes.append(visitante)
        return True

    def eliminar_visitante(self, cedula):
        """
        Elimina un visitante según la cédula.
        Retorna True si se eliminó correctamente, False si no se encontró.
        """
        for v in self._visitantes:
            if v.cedula == cedula:
                self._visitantes.remove(v)
                return True
        return False

    def listar_visitantes(self):
        """
        Devuelve la lista actual de visitantes registrados.
        """
        return self._visitantes