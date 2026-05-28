#escrituraylectura de todoslosarchivos JSON
#nodepende de nadie
import json #lee y escribe archivos JSON
import os #manejacarpetas y rutasde archivos

CARPETA ="datos" #seguardan los JSON

if not os.path.exists(CARPETA):
    os.makedirs(CARPETA) #sinoexiste una carpeta de datos, la crea 


def ruta_archivo(nombre_archivo):
    return os.path.join(CARPETA, nombre_archivo) #unelacarpeta con el nombre delarchivo 


def leer_json(nombre_archivo):
    archivo = ruta_archivo(nombre_archivo) #recibelnombredel archivo y creala ruta 
    if not os.path.exists(archivo): 
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump([], f)
        return [] #sinoexiste el archivo,locrea con una lista vacia y la retorna
    with open(archivo, "r", encoding="utf-8") as f:
        return json.load(f) #siexiste, lo abreen modolectura ("r")y cargalos datos con json.load

def escribir_json(nombre_archivo, datos):
    archivo = ruta_archivo(nombre_archivo)
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False) #abreel archivo enmodo escritura ("w") y guarda los datos

def agregar_registro(nombre_archivo, registro):
    registros = leer_json(nombre_archivo)
    registros.append(registro)
    escribir_json(nombre_archivo, registros)  #leedatosactuales yagrega el registrofinal conel append.