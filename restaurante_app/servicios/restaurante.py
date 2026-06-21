"""
Módulo: restaurante.py
Contiene la clase Restaurante, que gestiona las operaciones
principales del sistema: registro de productos, registro de
clientes y generación de pedidos.
"""

# Importamos las clases de modelos para poder trabajar con ellas
from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Administra los productos y clientes registrados en el sistema."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []   # Lista de objetos Producto
        self.clientes = []    # Lista de objetos Cliente

    def registrar_producto(self, producto):
        """Agrega un producto al menú del restaurante."""
        self.productos.append(producto)
        print(f"Producto registrado: {producto.nombre}")

    def registrar_cliente(self, cliente):
        """Agrega un cliente a la base de datos del restaurante."""
        self.clientes.append(cliente)
        print(f"Cliente registrado: {cliente.nombre}")

    def mostrar_menu(self):
        """Muestra en consola todos los productos disponibles."""
        print(f"\n--- Menú de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados todavía.")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        """Muestra en consola todos los clientes registrados."""
        print(f"\n--- Clientes de {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados todavía.")
        for cliente in self.clientes:
            print(cliente)

    def generar_pedido(self, cliente, lista_productos):
        """
        Genera un pedido para un cliente a partir de una lista de productos.
        Calcula el total a pagar y el tiempo estimado de espera
        (basado en el producto que más tiempo tarda en prepararse).
        """
        # Filtramos solo los productos disponibles
        productos_validos = [p for p in lista_productos if p.disponible]

        if not productos_validos:
            print("No se puede generar el pedido: ningún producto disponible.")
            return None

        total = sum(p.precio for p in productos_validos)
        tiempo_espera = max(p.tiempo_preparacion_min for p in productos_validos)

        pedido = {
            "cliente": cliente.nombre,
            "productos": [p.nombre for p in productos_validos],
            "total": round(total, 2),
            "tiempo_espera_min": tiempo_espera,
        }

        # Registramos el pedido en el historial del cliente
        cliente.registrar_pedido(pedido)

        print(f"\nPedido generado para {cliente.nombre}:")
        print(f"  Productos: {', '.join(pedido['productos'])}")
        print(f"  Total a pagar: ${pedido['total']:.2f}")
        print(f"  Tiempo estimado de espera: {pedido['tiempo_espera_min']} minutos")

        return pedido

    def __str__(self):
        return (f"Restaurante: {self.nombre} | "
                f"Productos registrados: {len(self.productos)} | "
                f"Clientes registrados: {len(self.clientes)}")
