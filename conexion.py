#pip install mysql-conector-python

# Scikit-learn:
# Proporciona herramientas para el aprendizaje automatico.
#incluye algoritmos para clasificacion, regresion, clustering y reduccion de dimensionalidad.
#TensorFlow y PyTorch:
#Son bibliotecas para el aprendizaje profundo.
#Permiten construir y entrenar redes neuronales.
#FLASK Y DJANGO
#OS

import mysql.connector
#import pymsql
def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="", # Reemplaza con tu contraseña
            database="clinica", # Reemplaza con el nombre de tu base de datos
            port=3306
        )
        print("Conexion a la base de datos establecida con exito.") # Mensaje de exito.
        return conexion
    except mysql.connector.Error as error: # Si hay un error de MySQL.
        print(f"Error inesperado: {error}")
        return None
    # finally:
        #Bloque finally, para futuras implementaciones. como cerrar la conexion.
        #if conexion.is_connected():
            #conexion.close()
        #print("Conexion cerrada")


conexion = conectar_bd()