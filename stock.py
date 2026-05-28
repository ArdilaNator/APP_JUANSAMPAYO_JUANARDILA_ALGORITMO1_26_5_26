#maneja todo el inventario. agrega,buscar,verificar disponibilidad
#dende de prenda y repositorio
from prenda import Prenda
from repositorio_json import leer_json, escribir_json  #importa funcionesdelectura y escriturade JSON


class Stock:
    def __init__(self):
        self.prendas = []  #listavacia, se vallenando al cargarelstock desde JSON
    def agregar_prenda(self, prenda):
        self.prendas.append(prenda)
        self.guardar_stock() #recibelaprenda y la agregaenseguida al json

    def buscar_prenda(self, id_prenda):
        for prenda in self.prendas:
            if prenda.id_prenda == id_prenda: #buscala prenda y la compara con la id
                return prenda
        return None
    
    def listar_prendas(self):
        if len(self.prendas) == 0:
            print(" No hay prendas en el inventario :(")
            return
        for prenda in self.prendas:
            prenda.mostrar_info() #muestratodaslas prendasaunque no hayastock, esto love el ADMIN

    def listar_disponibles(self): 
        disponibles = []
        for prenda in self.prendas:
            if prenda.cantidad > 0:
                disponibles.append(prenda)
        if len(disponibles) == 0:
            print(" No hay prendas disponibles.")
            return
        for prenda in disponibles:
            prenda.mostrar_info() #muestratodas lasprendas con stock, esto love el CLIENTE

    def verificar_disponibilidad(self, id_prenda, cantidad):
        prenda = self.buscar_prenda(id_prenda)
        if prenda is None:
            return False
        return prenda.cantidad >= cantidad #buscalaprenda/compara stock vs cant solicitada 

    def entrada_stock(self, id_prenda, cantidad):
        prenda = self.buscar_prenda(id_prenda)
        if prenda is not None:
            prenda.cantidad += cantidad
            self.guardar_stock()
            return True
        return False 

    def salida_stock(self, id_prenda, cantidad):
        prenda = self.buscar_prenda(id_prenda)
        if prenda is not None and prenda.cantidad >= cantidad:
            prenda.cantidad -= cantidad  #se resta a la cantidad de inventario
            self.guardar_stock()
            return True
        return False

    def devolucion_stock(self, id_prenda, cantidad):
        prenda = self.buscar_prenda(id_prenda)
        if prenda is not None:
            prenda.cantidad += cantidad
            self.guardar_stock()
            return True
        return False

    def ajuste_stock(self, id_prenda, nueva_cantidad):
        prenda = self.buscar_prenda(id_prenda)
        if prenda is not None:
            prenda.cantidad = nueva_cantidad  #remplaza la cantidad de inventario que ponga el admin vs la que hay
            self.guardar_stock()
            return True
        return False  

    def generar_id(self):
        if len(self.prendas) == 0:
            return 1
        ids = []
        for p in self.prendas:
            ids.append(p.id_prenda)
        return max(ids) + 1 

    def guardar_stock(self):
        datos = []
        for prenda in self.prendas:
            datos.append(prenda.to_dict()) #conviertelasprendas en diccionarios
        escribir_json("prendas.json", datos)

    def cargar_stock(self):  #cargael inv desde archivo JSON
        datos = leer_json("prendas.json") 
        self.prendas = [] 
        for d in datos:
            self.prendas.append(Prenda(d["id_prenda"], d["nombre"], d["tipo"],
                                       d["color"], d["talla"], d["precio"], d["cantidad"]))