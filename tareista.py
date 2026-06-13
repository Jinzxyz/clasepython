def informacion(marca, modelo, memoria_ram, sistemaOperativo='LinuxOS'):
    print(f' {marca},  {modelo}, {memoria_ram}, {sistemaOperativo}')
informacion('xiaomi','ultra','12 gb de ram')

def usuario (modelo, marca, tipoUsuario='invitado'):
    print(f'su modelo es {modelo} dando una marca {marca} y todos los {tipoUsuario} pueden probarlo')
usuario('xiaomi','ultra','invitados')