class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def agregar_producto(self):
        print(f"Agregando el producto{self.nombre} al inbentario")
    def descuento(self, porcentaje:float):
        if 0< porcentaje <100:
            descuento =self.precio(porcentaje/100)
            self.precio -= descuento
def calcular_valor_inventario(producto:list{Producto})->float:
    total = 0.0
    for prod in producto:
         total+= prod.precio * prod.stock
    return total
p1 = Producto("Teclado",20, 15)
p2 = Producto("Mouse",220, 5)

p2.descuento(5)
inventario = [p1.p2]
valor_total = calcular_valor_inventario(inventario)