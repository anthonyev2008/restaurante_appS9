"""
Paquete modelos.

Agrupa las clases que representan las entidades del negocio:
Producto (clase base), Bebida (hereda de Producto) y Usuario.
"""

from .producto import Producto
from .bebida import Bebida
from .usuario import Usuario

__all__ = ["Producto", "Bebida", "Usuario"]
