"""
Módulo: main.py
Punto de arranque del sistema de gestión de restaurante.
Aquí se crean los objetos, se registran en el servicio principal
y se demuestra el funcionamiento general del programa.
"""

# Importamos las clases necesarias desde sus respectivos módulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Creamos el restaurante (servicio principal del sistema)
    mi_restaurante = Restaurante("La Sazón Criolla")

    # Creamos algunos productos del menú
    ceviche = Producto("Ceviche de camarón", "entrada", 8.50, 15)
    seco_pollo = Producto("Seco de pollo", "plato fuerte", 7.00, 25)
    jugo_naranja = Producto("Jugo de naranja", "bebida", 2.00, 5)
    flan = Producto("Flan de caramelo", "postre", 3.50, 10)

    # Registramos los productos en el restaurante
    mi_restaurante.registrar_producto(ceviche)
    mi_restaurante.registrar_producto(seco_pollo)
    mi_restaurante.registrar_producto(jugo_naranja)
    mi_restaurante.registrar_producto(flan)

    # Creamos algunos clientes
    cliente1 = Cliente("María Pérez", "0102030405", "0991234567", es_frecuente=True)
    cliente2 = Cliente("Jorge Sánchez", "0506070809", "0987654321")

    # Registramos los clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # Mostramos el estado actual del restaurante
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

    # Generamos pedidos de ejemplo para demostrar el funcionamiento
    mi_restaurante.generar_pedido(cliente1, [ceviche, seco_pollo, jugo_naranja])
    mi_restaurante.generar_pedido(cliente2, [flan, jugo_naranja])

    # Mostramos el resumen final de cada cliente, incluyendo lo gastado
    print("\n--- Resumen final de clientes ---")
    print(cliente1)
    print(f"Total gastado por {cliente1.nombre}: ${cliente1.total_gastado():.2f}")
    print(cliente2)
    print(f"Total gastado por {cliente2.nombre}: ${cliente2.total_gastado():.2f}")

    # Mostramos el resumen general del restaurante usando __str__()
    print("\n--- Resumen del restaurante ---")
    print(mi_restaurante)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
