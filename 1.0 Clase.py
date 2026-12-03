# CREANDO CLASES Y OBJETOSS

class Restaurante:
    def agregar_restaurante(self,nombre): #el self es lo que se requiere para guardar la informacion
        self.nombre = nombre #atributo de la clase aqui es donde se almacena los datos del restaurante
        print (f"agregar restaurante...{self.nombre}")

class Carro:
    def agregar_carro(self,marca,modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        print(f"agregar carro...{self.marca,self.modelo, self.color}")
class Sitio_Turisticos:
    def agregar_sitio(self, nombre, ciudad, tipo, atractivo):
        self.nombre = nombre
        self.ciudad = ciudad
        self.tipo = tipo
        self.atractivo = atractivo
        print(f"El mejor sitio turistico del mundo es {self.nombre, self.ciudad, self.tipo}y su atractivo es{self.atractivo}")
    def visitar_sitio(self):
        print(f"estamos visitando {self.nombre} ")



sitio = Sitio_Turisticos()
sitio.agregar_sitio ("baños termales", "San Juan", "hotel y balmario", "agua termales")

carro = Carro()
carro.agregar_carro("fiat", "palio", "azul")
print(f"La marca de mi carro es: {carro.marca}") #imprimir objetos
carro2 = Carro()
carro.agregar_carro("ford", "fortuna", "negro")
print(f"La marca de mi carro es: {carro.marca} el modelo: {carro2.modelo} el color: {carro2.color}")




#Instanciar la clase
restaurante = Restaurante()
restaurante.agregar_restaurante("El pollo loco")
restaurante.mostrar_informacion()


#PUEDO CREAR DIFERENTES OBJETOS USANDO UNA MISMA CLASE

restaurante2 = Restaurante()
restaurante2.agregar_restaurante("El cochino andante")
restaurante2.mostrar_informacion()


#Imprimir los objetos
print(f"El nombre del restaurante es: {restaurante.nombre}")
print(f"el nombre del restaurante es: {restaurante2.nombre}")