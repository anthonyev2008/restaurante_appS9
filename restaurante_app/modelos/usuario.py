"""
Módulo: modelos/usuario.py

Contiene la clase Usuario, que representa de forma GENERAL a una
persona registrada en el sistema (identificación, nombre y correo).

Se mantiene deliberadamente general y sin especializar: en esta etapa
del curso NO se implementa ninguna jerarquía de tipos de usuario
(cliente, empleado, administrador, etc.). Esa especialización podrá
agregarse más adelante mediante herencia -tal como se hizo con
Bebida a partir de Producto- sin necesidad de modificar esta clase
base ni el servicio que la utiliza.
"""


class Usuario:
    """Representa a una persona registrada en el sistema."""

    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    # ------------------------------------------------------------------
    # Propiedad: identificacion
    # ------------------------------------------------------------------
    @property
    def identificacion(self) -> str:
        return self._identificacion

    @identificacion.setter
    def identificacion(self, nueva_identificacion: str) -> None:
        if not nueva_identificacion or not nueva_identificacion.strip():
            raise ValueError("La identificación del usuario no puede estar vacía.")
        self._identificacion = nueva_identificacion.strip()

    # ------------------------------------------------------------------
    # Propiedad: nombre
    # ------------------------------------------------------------------
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str) -> None:
        if not nuevo_nombre or not nuevo_nombre.strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")
        self._nombre = nuevo_nombre.strip()

    # ------------------------------------------------------------------
    # Propiedad: correo
    # ------------------------------------------------------------------
    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, nuevo_correo: str) -> None:
        if not nuevo_correo or "@" not in nuevo_correo:
            raise ValueError("El correo del usuario no es válido.")
        self._correo = nuevo_correo.strip()

    def mostrar_informacion(self) -> str:
        """Devuelve una representación legible de los datos del usuario."""
        return f"[{self.identificacion}] {self.nombre} | Correo: {self.correo}"
