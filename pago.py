#nodepende de nadie
#clasepadre metododepago. 4 hijas:efectivo,transferencia,tarjeta,pse
from datetime import datetime

class MetodoPago: #clasepadre
    def __init__(self, tipo):
        self.tipo = tipo
    def procesar_pago(self, total): #totalnose usa en la clasepadre pero si en las hijas 
        pass  #espacioreservado para metodos de las hijas
    def to_dict(self, id_pago, id_compra, total): #convierteelpago a diccionario para JSON
        return {
            "id_pago": id_pago,
            "id_compra": id_compra,
            "tipo": self.tipo,
            "total": total,
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

class PagoEfectivo(MetodoPago):
    def __init__(self):
        super().__init__("efectivo") # super().__init__ heredan
    def procesar_pago(self, total): #POLIMORFISMO:sobreescribe procesar_pago con su propio mensaje
        print(f"  Pago en efectivo procesado por ${total:,.0f}")
        return True

class PagoTransferencia(MetodoPago):
    def __init__(self):
        super().__init__("transferencia")
    def procesar_pago(self, total):
        print(f"  Pago por transferencia procesado por ${total:,.0f}")
        print("  Referencia: TRF-" + datetime.now().strftime("%Y%m%d%H%M%S"))
        return True

class PagoTarjeta(MetodoPago):
    def __init__(self):
        super().__init__("tarjeta")
    def procesar_pago(self, total):
        print(f"  Pago con tarjeta procesado por ${total:,.0f}")
        print("  Ultimos 4 digitos: ****")
        return True

class PagoPSE(MetodoPago):
    def __init__(self):
        super().__init__("PSE")
    def procesar_pago(self, total):
        print(f"  Pago por PSE procesado por ${total:,.0f}")
        print("  Redirigiendo a entidad bancaria...")
        return True
