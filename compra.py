#nodepende de nadie
from datetime import datetime #libreria de python, cuandose realiza la compra , extrae de mi computador la hora y diaexacto

class Compra:

    def __init__(self, id_compra, documento_usuario, productos, total, metodo_pago):
        self.id_compra = id_compra
        self.documento_usuario = documento_usuario
        self.productos = productos
        self.total = total
        self.metodo_pago = metodo_pago
        self.fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S") #strftime convierte fehca conelformato 
                                    #formatea para que se vea un mejordiseño de la hora y dia
    def generar_resumen(self):
        print("           RESUMEN DE COMPRA")
        print(f"Compra no.: {self.id_compra}")
        print(f"Fecha: {self.fecha}")
        print(f"Cliente: {self.documento_usuario}")
        print("Productos:")
        i = 1
        for p in self.productos:
            subtotal = p["precio"] * p["cantidad"]
            print(f"{i}. {p['nombre']} | {p['color']} | {p['talla']} | x{p['cantidad']} | ${subtotal:}")
            i += 1
        print(f"  Total: ${self.total:,.0f}")
        print(f"  Metodo de pago: {self.metodo_pago}")

    def to_dict(self):  #conviertelacompra a diccionario para guardar en JSON
        return {
            "id_compra": self.id_compra,
            "documento_usuario": self.documento_usuario,
            "productos": self.productos,
            "total": self.total,
            "metodo_pago": self.metodo_pago,
            "fecha": self.fecha
        }

