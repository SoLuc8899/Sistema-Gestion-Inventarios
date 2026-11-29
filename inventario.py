
from abc import ABC, abstractmethod

# Clase abstracta que establece las características
# y comportamientos comunes de todos los productos.
class Producto(ABC):

    def __init__(self, nombre, codigo, precio, cantidad):
        self.nombre = nombre
        self.codigo = codigo
        self.precio = precio
        self.cantidad = cantidad

    def calcular_valor(self):
        return self.precio * self.cantidad

    @abstractmethod
    def mostrar_detalles(self):
        pass


# Clase derivada para productos electrónicos.
class Electronico(Producto):

    def __init__(self, nombre, codigo, precio, cantidad,
                 marca, garantia):
        super().__init__(nombre, codigo, precio, cantidad)
        self.marca = marca
        self.garantia = garantia

    def mostrar_detalles(self):
        print(f"Electrónico: {self.nombre}")
        print(f"Marca: {self.marca}")
        print(f"Garantía: {self.garantia} meses")
        print(f"Valor total: ${self.calcular_valor():.2f}")


# Clase derivada para alimentos.
class Alimento(Producto):

    def __init__(self, nombre, codigo, precio, cantidad,
                 caducidad):
        super().__init__(nombre, codigo, precio, cantidad)
        self.caducidad = caducidad

    def mostrar_detalles(self):
        print(f"Alimento: {self.nombre}")
        print(f"Caducidad: {self.caducidad}")
        print(f"Valor total: ${self.calcular_valor():.2f}")


# Clase derivada para prendas de vestir.
class Ropa(Producto):

    def __init__(self, nombre, codigo, precio, cantidad,
                 talla, material):
        super().__init__(nombre, codigo, precio, cantidad)
        self.talla = talla
        self.material = material

    def mostrar_detalles(self):
        print(f"Ropa: {self.nombre}")
        print(f"Talla: {self.talla}")
        print(f"Material: {self.material}")
        print(f"Valor total: ${self.calcular_valor():.2f}")


# Programa principal.
# Se crean objetos de diferentes clases derivadas.
inventario = [
    Electronico("Laptop", "E001", 12000, 3,
                "Lenovo", 24),

    Alimento("Leche", "A001", 28, 20,
             "30/12/2026"),

    Ropa("Playera", "R001", 180, 10,
         "Mediana", "Algodón")
]

# Polimorfismo: se llama al mismo método para
# diferentes tipos de objetos.
print("===== SISTEMA DE INVENTARIO =====")

for producto in inventario:
    producto.mostrar_detalles()
    print("------------------------------")

# Cálculo general del valor del inventario.
total = sum(producto.calcular_valor()
            for producto in inventario)

print(f"Valor total del inventario: ${total:.2f}")