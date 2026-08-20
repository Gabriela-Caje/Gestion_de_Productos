class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    @property
    def valido(self):
        return self._precio is not None and self._stock is not None and self._precio > 1000 and self._stock >= 0

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor <= 1000:
            print(f"El producto '{self.nombre}' tiene que tener un precio mayor a 1000.")
            self._precio = None
        else:
            self._precio = valor

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, valor):
        if valor < 0:
            print(f"El producto '{self.nombre}' no puede tener un stock negativo.")
            self._stock = None
        else:
            self._stock = valor

    def vender(self, cantidad):
        if not self.valido:
            print(f"No se puede vender '{self.nombre}' porque no es válido.")
            return
        if cantidad > self._stock:
            print(f"No hay suficiente stock para vender {cantidad} unidades de {self.nombre}")
        else:
            self._stock -= cantidad
            print(f"Se vendieron {cantidad} unidades de {self.nombre}")

    def reponer(self, cantidad):
        if not self.valido:
            print(f"No se puede reponer '{self.nombre}' porque no es válido.")
            return
        if cantidad < 0:
            print("No se puede reponer una cantidad negativa.")
        else:
            self._stock += cantidad
            print(f"Se repusieron {cantidad} unidades de {self.nombre}")

    def esta_agotado(self):
        return self._stock == 0


productos = [
    Producto("Mouse", 1500, 10),
    Producto("Teclado", 450, 5),
    Producto("Monitor", 10000, 0),
    Producto("Impresora", 5000, 0),
    Producto("Auriculares", 800, -17)
]

productos_validos = [p for p in productos if p.valido]

if len(productos_validos) > 0:
    productos_validos[0].vender(5)
if len(productos_validos) > 2:
    productos_validos[2].vender(1)
if len(productos_validos) > 3:
    productos_validos[3].vender(2)

print("\nProductos agotados:")
for producto in productos:
    if producto.esta_agotado():
        print(f"- {producto.nombre}")
