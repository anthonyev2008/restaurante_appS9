# Sistema de Restaurante — restaurante_app (Semana 9)

**Estudiante:** Anthony Jorlayn Espin Vintimilla
**Asignatura:** Programación Orientada a Objetos — Semana 9

## 1. Descripción del sistema

Aplicación de consola en Python que administra **productos** (y
**bebidas**, como caso especializado) y **usuarios** de un
restaurante. Evoluciona el proyecto de la Semana 8: se pasó del
manejo de objetos individuales a la **administración organizada de
colecciones**, incorporando búsqueda, actualización y eliminación de
productos, y aplicando de forma funcional las cuatro estructuras de
datos principales de Python: `list`, `tuple`, `dict` y `set`.

Todos los objetos se crean a partir de datos ingresados por el
usuario mediante `input()` en un menú interactivo de consola.

## 2. Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py       # Expone Producto, Bebida y Usuario
│   ├── producto.py       # Clase Producto (clase base)
│   ├── bebida.py         # Clase Bebida (hereda de Producto)
│   └── usuario.py        # Clase Usuario (entidad general)
├── servicios/
│   ├── __init__.py       # Expone Restaurante
│   └── restaurante.py    # Clase Restaurante (servicio)
└── main.py                # Menú interactivo / punto de arranque
```

## 3. Responsabilidad de cada componente

| Componente | Responsabilidad |
|---|---|
| `Producto` | Representar los datos de un producto (código, nombre, categoría, precio) y mostrarlos mediante `mostrar_informacion()`. Valida cada campo mediante `@property`/`@setter`. |
| `Bebida` | Especialización de `Producto` (**es un** producto) que además tiene `tamaño`. Reutiliza y extiende el comportamiento de `Producto` sin modificarlo. |
| `Usuario` | Representar de forma **general** a una persona registrada en el sistema (identificación, nombre, correo). Aún no tiene subtipos (cliente/empleado/administrador); esa jerarquía se agregará en una etapa posterior. |
| `Restaurante` | Servicio que administra las colecciones de productos y usuarios: registrar, buscar, actualizar, eliminar y listar productos; registrar y listar usuarios; obtener categorías únicas. Es el único lugar del sistema que toca las listas internas. |
| `main.py` | Interactuar con el usuario por consola, mostrar el menú, crear los objetos y llamar a los métodos públicos de `Restaurante`. Nunca administra las colecciones directamente. |

## 4. Uso de list, tuple, dict y set

| Estructura | Dónde se usa | Para qué |
|---|---|---|
| **list** (`list`) | `Restaurante._productos` y `Restaurante._usuarios` | Son colecciones dinámicas: crecen y se reducen en tiempo de ejecución conforme se registran, actualizan o eliminan productos y usuarios. |
| **tuple** (`tuple`) | `OPCIONES_MENU` en `main.py` | Representa el texto de las opciones del menú principal, información que debe permanecer **estable** durante toda la ejecución (no cambia según lo que haga el usuario), a diferencia de las listas de productos/usuarios. |
| **dict** (`dict`) | `acciones` dentro de `main()` | Asocia cada **opción del menú** (clave, por ejemplo `"3"`) con la **función** que debe ejecutarse (valor, por ejemplo `actualizar_producto`). Es una relación clara clave → valor que evita una cadena larga de `if/elif`. |
| **set** (`set`) | `Restaurante.obtener_categorias()` | Devuelve las categorías de productos **sin duplicados**: no importa cuántas veces se repita una categoría entre los productos registrados, cada una debe mostrarse una sola vez. |

## 5. Relación entre Producto y Bebida

`Bebida` hereda de `Producto` (`class Bebida(Producto)`) porque una
bebida **es un tipo de producto**. Su constructor llama a
`super().__init__(...)` para reutilizar la inicialización y las
validaciones de `Producto`, y su `mostrar_informacion()` llama a
`super().mostrar_informacion()` para reutilizar el texto base.
Gracias a esto, `Restaurante` puede registrar, buscar, actualizar,
eliminar y listar objetos `Bebida` usando exactamente las mismas
operaciones que usa para un `Producto` normal, sin ninguna condición
especial (sustitución de Liskov).

`Usuario`, en cambio, no tiene relación de herencia con nada todavía:
es una entidad general e independiente, tal como lo pide la
consigna de esta semana.

## 6. Menú interactivo

```
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Buscar producto
3. Actualizar producto
4. Eliminar producto
5. Listar productos
----------------------------------------
6. Registrar usuario
7. Listar usuarios
----------------------------------------
8. Mostrar categorías
9. Salir
```

Al registrar un producto, si se ingresa `bebida` como categoría, el
sistema solicita además el tamaño y crea un objeto `Bebida` en lugar
de un `Producto` genérico; ambos se guardan en la misma lista y se
muestran mediante el mismo método `mostrar_informacion()`
(polimorfismo).

Cada opción del menú llama, a través del diccionario `acciones`, a
una función de `main.py` que solicita los datos con `input()` y usa
los métodos de `Restaurante` para registrar, buscar, actualizar,
eliminar o listar. `main.py` nunca recorre ni modifica las listas
internas del servicio directamente.

## 7. Cómo ejecutar el programa

```bash
cd restaurante_app
python main.py
```

## 8. Reflexión

Elegir la estructura de datos correcta no es un detalle de sintaxis,
sino una decisión de diseño: usar una `lista` donde los datos cambian
en tiempo de ejecución (productos, usuarios), una `tupla` donde deben
permanecer fijos (las opciones del menú), un `diccionario` donde
existe una relación directa entre una clave y un valor (opción →
función), y un `conjunto` donde solo importa la unicidad de los datos
(categorías) hace que el código sea más claro, más fácil de mantener
y menos propenso a errores que si todo se manejara con listas y
condicionales. Además, mantener la administración de las colecciones
dentro del servicio `Restaurante` -y no en `main.py`- permite que el
programa siga creciendo en las próximas semanas (por ejemplo, con
nuevos tipos de usuario) sin tener que reescribir la lógica de
interacción por consola ya construida.
