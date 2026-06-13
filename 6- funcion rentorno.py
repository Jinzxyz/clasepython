#FUNCIONES QUE RETORNAN VALORES
# son funciones para devolver el valor almacenado en una variable pasada como un argumento
def info(nombre):
    return nombre
empleado =info('jenny')
empleado2 =info ('janysss')
print(empleado)
print(empleado2)


def sumar(a, b):
    return a + b
resultado = sumar(15, 13)
print(resultado)

def pizza(a,b,c):
     return a,b,c
pizzaCocinada = pizza('salsa','mazi','tocineta')
print (pizzaCocinada)