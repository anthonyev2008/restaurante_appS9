"""
Módulo: modelos/producto.py

Contiene la clase Producto, clase BASE que representa un producto
general del restaurante. Aplica encapsulación mediante @property y
@setter, e implementa el método mostrar_informacion(), que será
reutilizado y sobrescrito por las clases hijas (por ejemplo, Bebida).
"""


class Producto:
    """Representa un producto general del restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # ------------------------------------------------------------------
    # Propiedad: codigo
    # ------------------------------------------------------------------
    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, nuevo_codigo: str) -> None:
        if not nuevo_codigo or not nuevo_codigo.strip():
            raise ValueError("El código del producto no puede estar vacío.")
        self._codigo = nuevo_codigo.strip()

    # ------------------------------------------------------------------
    # Propiedad: nombre
    # ------------------------------------------------------------------
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str) -> None:
        if not nuevo_nombre or not nuevo_nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = nuevo_nombre.strip()

    # ------------------------------------------------------------------
    # Propiedad: categoria
    # ------------------------------------------------------------------
    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, nueva_categoria: str) -> None:
        if not nueva_categoria or not nueva_categoria.strip():
            raise ValueError("La categoría del producto no puede estar vacía.")
        self._categoria = nueva_categoria.strip()

    # ------------------------------------------------------------------
    # Propiedad: precio
    # ------------------------------------------------------------------
    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio: float) -> None:
        if nuevo_precio <= 0:
            raise ValueError("El precio del producto debe ser mayor que cero.")
        self._precio = nuevo_precio

    def mostrar_informacion(self) -> str:
        """
        Devuelve una representación legible del producto. Las clases
        hijas (como Bebida) sobrescriben este método para añadir sus
        propios datos sin modificar esta implementación base
        (principio abierto/cerrado).
        """
        return (f"[{self.codigo}] {self.nombre} | Categoría: {self.categoria} "
                f"| Precio: ${self.precio:.2f}")
