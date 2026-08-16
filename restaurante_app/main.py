"""
Módulo: main.py

Punto de arranque del sistema de restaurante (Semana 9). Muestra el
menú interactivo, solicita los datos al usuario mediante input(),
crea los objetos (Producto, Bebida o Usuario) y delega TODO el
registro, la búsqueda, la actualización, la eliminación y el
almacenamiento a la clase de servicio Restaurante. main.py nunca
accede directamente a las listas internas del servicio; solo llama a
sus métodos públicos.

Flujo general:
    usuario selecciona opción -> main.py solicita o recibe los datos
    necesarios -> main.py utiliza el servicio Restaurante ->
    Restaurante procesa la operación solicitada -> se consulta o
    modifica la colección correspondiente -> main.py presenta el
    resultado al usuario.
"""

from typing import Callable

from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante

# Tupla: las opciones del menú principal son información que debe
# permanecer ESTABLE durante toda la ejecución del programa (no
# cambian según lo que haga el usuario), por lo que se representan
# como una tupla en lugar de una lista.
OPCIONES_MENU: tuple[str, ...] = (
    "1. Registrar producto",
    "2. Buscar producto",
    "3. Actualizar producto",
    "4. Eliminar producto",
    "5. Listar productos",
    "6. Registrar usuario",
    "7. Listar usuarios",
    "8. Mostrar categorías",
    "9. Salir",
)


def mostrar_menu() -> None:
    """Imprime en consola las opciones del menú principal a partir de OPCIONES_MENU."""
    print("=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)
    for opcion in OPCIONES_MENU[0:5]:
        print(opcion)
    print("-" * 40)
    for opcion in OPCIONES_MENU[5:7]:
        print(opcion)
    print("-" * 40)
    for opcion in OPCIONES_MENU[7:9]:
        print(opcion)


def solicitar_precio() -> float:
    """Pide un precio por consola hasta recibir un número válido."""
    while True:
        precio_texto = input("Precio: ")
        try:
            return float(precio_texto)
        except ValueError:
            print("Ingrese un valor numérico válido para el precio (ej. 4.50).")


# ----------------------------------------------------------------------
# Opciones sobre productos
# ----------------------------------------------------------------------
def registrar_producto(restaurante: Restaurante) -> None:
    """
    Solicita los datos de un producto y lo registra en Restaurante. Si
    la categoría ingresada es "bebida", se crea una Bebida (que
    también pide el tamaño) en lugar de un Producto genérico. Gracias
    a la sustitución de Liskov, restaurante.registrar_producto()
    recibe ambos tipos sin ninguna condición especial.
    """
    print("\n--- Registrar nuevo producto ---")
    codigo = input("Código del producto: ")
    nombre = input("Nombre del producto: ")
    categoria = input("Categoría del producto (use 'bebida' para bebidas): ")
    precio = solicitar_precio()

    try:
        if categoria.strip().lower() == "bebida":
            tamano = input("Tamaño de la bebida (Pequeña/Mediana/Grande): ")
            nuevo_producto: Producto = Bebida(codigo, nombre, categoria, precio, tamano)
        else:
            nuevo_producto = Producto(codigo, nombre, categoria, precio)
        restaurante.registrar_producto(nuevo_producto)
    except ValueError as error:
        print(f"No se pudo registrar el producto: {error}")
        return

    print(f"Producto '{nuevo_producto.nombre}' registrado correctamente.")


def buscar_producto(restaurante: Restaurante) -> None:
    """Solicita un código y muestra el producto correspondiente, si existe."""
    print("\n--- Buscar producto ---")
    codigo = input("Código del producto a buscar: ")
    producto = restaurante.buscar_producto(codigo)
    if producto is None:
        print(f"No se encontró ningún producto con el código '{codigo}'.")
        return
    print(producto.mostrar_informacion())


def actualizar_producto(restaurante: Restaurante) -> None:
    """
    Busca un producto por código y actualiza únicamente los campos que
    el usuario decida cambiar (dejar vacío conserva el valor actual).
    """
    print("\n--- Actualizar producto ---")
    codigo = input("Código del producto a actualizar: ")
    producto = restaurante.buscar_producto(codigo)
    if producto is None:
        print(f"No se encontró ningún producto con el código '{codigo}'.")
        return

    print("Deje un campo vacío para conservar el valor actual.")
    nombre = input(f"Nuevo nombre [{producto.nombre}]: ").strip()
    categoria = input(f"Nueva categoría [{producto.categoria}]: ").strip()
    precio_texto = input(f"Nuevo precio [{producto.precio:.2f}]: ").strip()

    precio: float | None = None
    if precio_texto:
        try:
            precio = float(precio_texto)
        except ValueError:
            print("El precio ingresado no es válido; se conservará el precio actual.")

    try:
        restaurante.actualizar_producto(
            codigo,
            nombre=nombre or None,
            categoria=categoria or None,
            precio=precio,
        )
    except ValueError as error:
        print(f"No se pudo actualizar el producto: {error}")
        return

    print(f"Producto '{codigo}' actualizado correctamente.")


def eliminar_producto(restaurante: Restaurante) -> None:
    """Solicita un código y elimina el producto correspondiente, si existe."""
    print("\n--- Eliminar producto ---")
    codigo = input("Código del producto a eliminar: ")
    if restaurante.eliminar_producto(codigo):
        print(f"Producto '{codigo}' eliminado correctamente.")
    else:
        print(f"No se encontró ningún producto con el código '{codigo}'.")


def listar_productos(restaurante: Restaurante) -> None:
    """Muestra todos los productos y bebidas registrados."""
    print("\n--- Lista de productos ---")
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados todavía.")
        return
    # Polimorfismo: se llama al mismo método mostrar_informacion() sin
    # importar si el objeto es Producto o Bebida; cada uno responde
    # con su propia implementación (no se usan condiciones de tipo).
    for producto in productos:
        print(producto.mostrar_informacion())


def mostrar_categorias(restaurante: Restaurante) -> None:
    """Muestra las categorías únicas registradas, usando el conjunto del servicio."""
    print("\n--- Categorías registradas ---")
    categorias = restaurante.obtener_categorias()
    if not categorias:
        print("No hay categorías registradas todavía.")
        return
    # El conjunto no garantiza orden; se ordena solo para mostrarlo de
    # forma más legible (el almacenamiento sigue siendo un set).
    for categoria in sorted(categorias):
        print(f"- {categoria}")


# ----------------------------------------------------------------------
# Opciones sobre usuarios
# ----------------------------------------------------------------------
def registrar_usuario(restaurante: Restaurante) -> None:
    """Solicita los datos de un usuario y lo registra en Restaurante."""
    print("\n--- Registrar nuevo usuario ---")
    identificacion = input("Identificación del usuario: ")
    nombre = input("Nombre del usuario: ")
    correo = input("Correo del usuario: ")

    try:
        nuevo_usuario = Usuario(identificacion=identificacion, nombre=nombre, correo=correo)
        restaurante.registrar_usuario(nuevo_usuario)
    except ValueError as error:
        print(f"No se pudo registrar el usuario: {error}")
        return

    print(f"Usuario '{nuevo_usuario.nombre}' registrado correctamente.")


def listar_usuarios(restaurante: Restaurante) -> None:
    """Muestra todos los usuarios registrados."""
    print("\n--- Lista de usuarios ---")
    usuarios = restaurante.listar_usuarios()
    if not usuarios:
        print("No hay usuarios registrados todavía.")
        return
    for usuario in usuarios:
        print(usuario.mostrar_informacion())


def main() -> None:
    """Función principal: mantiene el sistema en ejecución hasta salir."""
    restaurante = Restaurante("Mi Restaurante")

    # Diccionario: asocia cada opción del menú (clave) con la función
    # que debe ejecutarse (valor). Es una relación clave -> valor clara,
    # por lo que un dict es la estructura adecuada (evita una cadena
    # larga de if/elif para decidir qué hacer).
    acciones: dict[str, Callable[[Restaurante], None]] = {
        "1": registrar_producto,
        "2": buscar_producto,
        "3": actualizar_producto,
        "4": eliminar_producto,
        "5": listar_productos,
        "6": registrar_usuario,
        "7": listar_usuarios,
        "8": mostrar_categorias,
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "9":
            print("Saliendo del sistema. ¡Hasta luego!")
            break

        accion = acciones.get(opcion)
        if accion is None:
            print("Opción inválida. Intente nuevamente.")
            continue

        accion(restaurante)


if __name__ == "__main__":
    main()
