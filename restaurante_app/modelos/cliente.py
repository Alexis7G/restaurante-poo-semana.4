"""
Módulo: cliente.py
Contiene la clase Cliente, que representa a una persona que
realiza pedidos dentro del restaurante.
"""


class Cliente:
    """Representa a un cliente registrado en el restaurante."""

    def __init__(self, nombre, cedula, telefono, es_frecuente=False):
        # Datos personales del cliente
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono
        self.es_frecuente = es_frecuente
        self.historial_pedidos = []  # Lista de pedidos realizados por el cliente

    def registrar_pedido(self, pedido):
        """Agrega un pedido al historial del cliente."""
        self.historial_pedidos.append(pedido)

    def total_gastado(self):
        """Calcula cuánto ha gastado el cliente en todos sus pedidos."""
        return sum(pedido["total"] for pedido in self.historial_pedidos)

    def __str__(self):
        # Representación legible del cliente para mostrar en consola
        tipo = "Frecuente" if self.es_frecuente else "Regular"
        return (f"{self.nombre} (Cédula: {self.cedula}) | Tel: {self.telefono} | "
                f"Cliente {tipo} | Pedidos realizados: {len(self.historial_pedidos)}")
