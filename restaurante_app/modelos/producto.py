"""
Módulo: producto.py
Contiene la clase Producto, que representa un plato o bebida
disponible en el menú del restaurante.
"""


class Producto:
    """Representa un producto del restaurante (plato, bebida, etc.)."""

    def __init__(self, nombre, categoria, precio, tiempo_preparacion_min, disponible=True):
        # Atributos básicos del producto
        self.nombre = nombre
        self.categoria = categoria  # Ej: "entrada", "plato fuerte", "bebida", "postre"
        self.precio = precio
        self.tiempo_preparacion_min = tiempo_preparacion_min  # tiempo estimado en minutos
        self.disponible = disponible

    def cambiar_disponibilidad(self, nuevo_estado):
        """Permite marcar el producto como disponible o agotado."""
        self.disponible = nuevo_estado

    def aplicar_descuento(self, porcentaje):
        """Aplica un descuento porcentual sobre el precio del producto."""
        if 0 <= porcentaje <= 100:
            self.precio = round(self.precio * (1 - porcentaje / 100), 2)
        else:
            print("Porcentaje de descuento inválido.")

    def __str__(self):
        # Representación legible del producto para mostrar en consola
        estado = "Disponible" if self.disponible else "Agotado"
        return (f"{self.nombre} | Categoría: {self.categoria} | "
                f"Precio: ${self.precio:.2f} | Tiempo: {self.tiempo_preparacion_min} min | {estado}")
