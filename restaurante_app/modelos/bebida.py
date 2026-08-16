"""
Módulo: modelos/bebida.py

Contiene la clase Bebida, que hereda de Producto. Una bebida ES un
producto (relación de herencia válida) que además necesita registrar
su tamaño. Bebida sobrescribe mostrar_informacion() para incluir este
dato adicional, reutilizando la implementación de Producto mediante
super() (principio abierto/cerrado: se extiende sin modificar).

Gracias al principio de sustitución de Liskov, cualquier lugar del
sistema que espere un objeto Producto (por ejemplo,
Restaurante.registrar_producto) puede recibir un objeto Bebida sin
generar errores ni comportamientos inesperados.
"""

from .producto import Producto


class Bebida(Producto):
    """Especialización de Producto para representar una bebida."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano = tamano

    @property
    def tamano(self) -> str:
        return self._tamano

    @tamano.setter
    def tamano(self, nuevo_tamano: str) -> None:
        if not nuevo_tamano or not nuevo_tamano.strip():
            raise ValueError("El tamaño de la bebida no puede estar vacío.")
        self._tamano = nuevo_tamano.strip()

    def mostrar_informacion(self) -> str:
        """
        Extiende mostrar_informacion() de Producto agregando el tamaño,
        sin duplicar ni reescribir la lógica ya definida en la clase
        base.
        """
        info_base = super().mostrar_informacion()
        return f"{info_base} | Tamaño: {self.tamano}"
