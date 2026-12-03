# OPERADORES DE COMPARACION
# == Igual a
# != Diferente de
# < Menor que
# > Mayor que
# <= Menor o igual que 
# >= Mayor o igual que

a = 5
b = 3
# igual = a == b # igual es False
# diferente = a != b #diferente es true
# mayor = a >= b # mayor es true
 
# CONDICIONAL
ahorro = 50
if ahorro >=50:
    print("Nos vamos de viaje")
else:
    print("no tenemos ahorros")

#REVISAMOS SI UN VALOR ES DIFERENTE EN PYTHON STRING
lenguaje = 'javascript'
if not lenguaje == 'python':
    print(f'super eres un crack de {lenguaje}')
else:
    print(f'no eres un crack de {lenguaje}')

#EVALUACON BOOLEAN
usuario_autenticado = True
if usuario_autenticado:
    print('el usuario se autentico con exito')

else:
    print('el usuario no se autentico vuelva a intentarlo')



#CONDICIONALES CON LIST
superheroes = ['superman','spiderman','mujer maravilla','hercules']
if 'superman' in superheroes:
    print(' amas a superman ')
else:
    print('tu superheroe no es batman')


tiposUsuarios= ['admin', 'superadmin', 'invitado']
if 'admin' in tiposUsuarios:
    print('tienes acceso a todos menos a borrar la bitacora')
else:
    print('no eres admin')