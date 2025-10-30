from abc import ABC, abstractmethod

# ===== Clase abstracta =====
class Producto(ABC):
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    @abstractmethod
    def mostrar_informacion(self):
        pass

    @abstractmethod
    def calcular_total(self):
        pass

# ===== Subclase Electrónico =====
class Electronico(Producto):
    def __init__(self, nombre, precio, cantidad, garantia):
        super().__init__(nombre, precio, cantidad)
        self.garantia = garantia

    def mostrar_informacion(self):
        return f"Electrónico: {self.nombre} - ${self.precio} - Garantía: {self.garantia} años"

    def calcular_total(self):
        return self.precio * self.cantidad

# ===== Subclase Alimento =====
class Alimento(Producto):
    def __init__(self, nombre, precio, cantidad, fecha_caducidad):
        super().__init__(nombre, precio, cantidad)
        self.fecha_caducidad = fecha_caducidad

    def mostrar_informacion(self):
        return f"Alimento: {self.nombre} - ${self.precio} - Caduca: {self.fecha_caducidad}"

    def calcular_total(self):
        return self.precio * self.cantidad

# ===== Subclase Ropa =====
class Ropa(Producto):
    def __init__(self, nombre, precio, cantidad, talla):
        super().__init__(nombre, precio, cantidad)
        self.talla = talla

    def mostrar_informacion(self):
        return f"Ropa: {self.nombre} - ${self.precio} - Talla: {self.talla}"

    def calcular_total(self):
        return self.precio * self.cantidad

# ===== Programa principal =====
def main():
    productos = [
        Electronico("Laptop", 12000, 2, 2),
        Alimento("Pan integral", 45, 5, "2025-12-01"),
        Ropa("Camisa", 350, 3, "M")
    ]

    print("=== Sistema de Inventario ===\n")
    total_general = 0

    for producto in productos:
        print(producto.mostrar_informacion())
        total = producto.calcular_total()
        print(f"Total del producto: ${total}\n")
        total_general += total

    print(f"Total general del inventario: ${total_general}")

# Punto de inicio del programa
if __name__ == "__main__":
    main()
