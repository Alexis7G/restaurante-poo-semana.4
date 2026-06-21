# Sistema de Gestión de Restaurante

**Estudiante:** Alexis Gustavo Gualán Gualán

## Descripción del sistema

Este proyecto implementa un sistema básico de gestión de restaurante utilizando
Programación Orientada a Objetos (POO) en Python. El sistema permite registrar
productos del menú (platos, bebidas y postres), registrar clientes y generar
pedidos a partir de los productos disponibles.

A diferencia de un simple registro de datos, el sistema calcula automáticamente
el **total a pagar** de cada pedido y el **tiempo estimado de espera**, tomando
en cuenta el tiempo de preparación de cada producto solicitado. Además, cada
cliente mantiene un historial de pedidos y un cálculo de su gasto total, lo que
permite distinguir entre clientes regulares y frecuentes.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── producto.py     -> Clase Producto: representa un plato, bebida o
│   │                      postre del restaurante (nombre, categoría, precio,
│   │                      tiempo de preparación, disponibilidad).
│   └── cliente.py       -> Clase Cliente: representa a una persona que
│                           realiza pedidos (datos personales, historial de
│                           pedidos, total gastado).
├── servicios/
│   └── restaurante.py   -> Clase Restaurante: gestiona las listas de
│                           productos y clientes, permite registrar
│                           elementos, mostrar el menú/clientes y generar
│                           pedidos calculando totales y tiempos de espera.
└── main.py               -> Punto de arranque del programa. Crea los
                             objetos, los registra en el restaurante y
                             demuestra el funcionamiento completo del
                             sistema mostrando resultados en consola.
```

Cada carpeta tiene una responsabilidad clara:

- **`modelos/`** contiene las clases que representan las entidades del
  negocio (qué *es* un producto, qué *es* un cliente).
- **`servicios/`** contiene la lógica que coordina esas entidades (cómo se
  *gestionan* productos, clientes y pedidos).
- **`main.py`** es el orquestador: crea los objetos y ejecuta el flujo
  del programa, sin contener lógica de negocio propia.

La comunicación entre archivos se realiza mediante **importaciones**
(`from modelos.producto import Producto`, etc.), lo que permite que cada
módulo se mantenga independiente y reutilizable.

## Cómo ejecutar el programa

```bash
cd restaurante_app
python3 main.py
```

## Reflexión sobre la modularización del software

Organizar un proyecto en módulos no es solo una cuestión de orden estético:
permite que cada parte del sistema tenga una única razón para cambiar. Si en
el futuro se necesita modificar cómo se calcula el tiempo de preparación de
un producto, solo se toca `producto.py`; si se necesita cambiar cómo se
gestionan los pedidos, solo se toca `restaurante.py`. Esta separación de
responsabilidades reduce el riesgo de introducir errores en partes del
sistema que no tienen relación con el cambio que se quiere hacer.

Además, trabajar con módulos facilita el trabajo en equipo: distintas
personas podrían encargarse de los modelos, los servicios o la interfaz
principal sin pisarse el trabajo entre sí. A nivel de aprendizaje, este
ejercicio ayudó a entender que la POO no es solo "crear clases", sino
pensar en cómo esas clases se relacionan, se importan y colaboran entre
sí para construir un sistema coherente y mantenible.
