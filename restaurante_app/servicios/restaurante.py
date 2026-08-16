"""
Módulo: servicios/restaurante.py

Contiene la clase Restaurante, capa de SERVICIO encargada de
administrar las colecciones de Producto y Usuario: registro,
búsqueda, actualización, eliminación y listado. Restaurante solo
conoce la clase Producto (no importa Bebida): gracias a la
sustitución de Liskov, cualquier objeto Bebida puede registrarse,
buscarse, actualizarse o eliminarse a través de la misma interfaz de
Producto, sin que este servicio necesite modificarse para soportar
nuevos tipos de producto (principio abierto/cerrado).

main.py NUNCA debe recorrer o modificar self._productos ni
self._usuarios directamente: toda la administración de las
colecciones vive aquí, dentro del servicio.
"""

from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """Servicio que administra las colecciones de productos y usuarios."""

    def __init__(self, nombre_restaurante: str) -> None:
        self.nombre_restaurante = nombre_restaurante
        # Una única lista para Producto y Bebida: Bebida ES un
        # Producto, así que no necesita una colección independiente.
        self._productos: list[Producto] = []
        self._usuarios: list[Usuario] = []

    # ------------------------------------------------------------------
    # Gestión de productos (y bebidas, que son un tipo de Producto)
    # ------------------------------------------------------------------
    def registrar_producto(self, producto: Producto) -> None:
        """
        Registra un Producto (o cualquier subclase, como Bebida) en la
        colección de productos, validando que el código no esté
        repetido.
        """
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden registrar objetos de tipo Producto.")
        if self.buscar_producto(producto.codigo) is not None:
            raise ValueError(f"Ya existe un producto registrado con el código '{producto.codigo}'.")
        self._productos.append(producto)

    def buscar_producto(self, codigo: str) -> Producto | None:
        """Busca un producto por su código. Devuelve None si no existe."""
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str | None = None,
        categoria: str | None = None,
        precio: float | None = None,
    ) -> bool:
        """
        Actualiza los campos indicados (distintos de None) del producto
        con el código dado. Devuelve True si el producto existía y se
        actualizó, False si no se encontró. Las validaciones de cada
        campo se aplican mediante los setters de Producto.
        """
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        if nombre is not None:
            producto.nombre = nombre
        if categoria is not None:
            producto.categoria = categoria
        if precio is not None:
            producto.precio = precio
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        """Elimina el producto con el código dado. Devuelve True si existía."""
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        """Devuelve la lista completa de productos (y bebidas) registrados."""
        return self._productos

    def obtener_categorias(self) -> set[str]:
        """
        Devuelve el CONJUNTO de categorías únicas registradas entre los
        productos actuales. Se usa un set porque no interesa cuántas
        veces se repite una categoría ni el orden en que se registró,
        solo qué categorías distintas existen.
        """
        return {producto.categoria for producto in self._productos}

    # ------------------------------------------------------------------
    # Gestión de usuarios
    # ------------------------------------------------------------------
    def registrar_usuario(self, usuario: Usuario) -> None:
        """Registra un Usuario validando que la identificación no se repita."""
        if not isinstance(usuario, Usuario):
            raise TypeError("Solo se pueden registrar objetos de tipo Usuario.")
        if self._existe_identificacion(usuario.identificacion):
            raise ValueError(
                f"Ya existe un usuario registrado con la identificación '{usuario.identificacion}'."
            )
        self._usuarios.append(usuario)

    def _existe_identificacion(self, identificacion: str) -> bool:
        """Indica si ya hay un usuario registrado con esa identificación."""
        return any(usuario.identificacion == identificacion for usuario in self._usuarios)

    def listar_usuarios(self) -> list[Usuario]:
        """Devuelve la lista completa de usuarios registrados."""
        return self._usuarios
