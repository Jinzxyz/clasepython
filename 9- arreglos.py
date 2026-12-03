##ARREGLOS O LIST EN PYTHON
meses= ['octubre','febrero','marzo']
print(meses)
print(meses[1]) #para imprimir la posicion en especifico
meses.sort() #
print(meses[1]) #para imrpimir la posicion en especifico
print(meses)

#obtener datos dentro de un arreglos
aprendiendo =f'estamos en el mes de {meses[0]}'
print(aprendiendo)


#reemplazar el valor de un arreglo
meses[2]= 'noviembre'
print(meses)


#ordenar elementos de la list
#Por defecto, sort() ordena los elementos en orden ascendente,
# Basado en la representacion unicode de los elementos.
# Esto significa que los numero se ordenan numericamente
# Las cadenas se ordenan alfabeticamente


# ITERADORES CORREN UN DETERMINADO NUMERO DE VECESS
# UN PIEZA DE CODIGO

meses= ['octubre','febrero', 'marzo']

#CICLO FOR
for mes in meses:
    print(meses)

print(f'Estoy viajando por el mundo en el mes de {meses}')

#imprimir numeros
#generar secuencias de numeros enteros
# imagina que quieres crear una lista de numeros del 0 al 9.
# En lugar de escribir cada numero manualmente
#Puedes usar range() para generar esta secuencia
# de manera automatica
#range() tambien acepta dos o trs argumentos:
#range(sart, stop, step)
#start: el numero inicial de la secuencia (incluido)
#stop: el numero final de la secuencia (no incluido)
#step: el incremento entre cada numero
# se se omite, el valor por defecto es 1

for numero in range(5,105,5):
    print(numero)