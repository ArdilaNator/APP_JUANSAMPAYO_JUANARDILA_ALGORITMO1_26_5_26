#clasecarrito : agregar,eliminar,modificar,calculartotal,confirmarcompra
class Carrito:

    def __init__(self):
        self.items = [] #carrito conlista vacia

    def agregar_producto(self, prenda, cantidad):
        for item in self.items:
            if item["id_prenda"] == prenda.id_prenda:
                item["cantidad"] += cantidad 
                print(f"  Se actualizo la cantidad de {prenda.nombre} en el carrito.")
                return  #recorrelos items. si laprenda esta en el carrito,le sumala nueva cantidad en vez de duplicarla
        self.items.append({
            "id_prenda": prenda.id_prenda,
            "nombre": prenda.nombre,
            "tipo": prenda.tipo,
            "color": prenda.color,
            "talla": prenda.talla,
            "precio": prenda.precio,
            "cantidad": cantidad
        })
        print(f"{prenda.nombre} agregado al carrito.") #silaprenda no estaba,la agregacomo un diccionario con sus datos

    def eliminar_producto(self, id_prenda):
        i = 0 #contador manual
        for item in self.items:
            if item["id_prenda"] == id_prenda: #compara id actualvs id que se quiere eliminar
                nombre = item["nombre"] #guardaelnombre antes de eliminarlo
                self.items.pop(i) #pop(i)elimina el item en suposicion de la lista.
                print(f"{nombre} eliminado del carrito.")
                return True
            i += 1
        print("Producto no encontrado en el carrito.") 
        return False 

    def modificar_cantidad(self, id_prenda, nueva_cantidad):
        for item in self.items:
            if item["id_prenda"] == id_prenda: #compara el id delitem con el que busca
                item["cantidad"] = nueva_cantidad #remplazala nueva cantidad
                print(f"  Cantidad de {item['nombre']} actualizada a {nueva_cantidad}.") #
                return True
        print("Producto no encontrado en el carrito.")
        return False

    def calcular_total(self): #recorrecada item, 
        total = 0
        for item in self.items:
            total += item["precio"] * item["cantidad"] #multiplica precioxcantidad  y se vasumando
        return total

    def mostrar_carrito(self):
        if len(self.items) == 0:
            print("El carrito esta vacio.")
            return
        print("Productos en tu carrito:")
        i = 1  #enumera los items del carrito
        for item in self.items:
            subtotal = item["precio"] * item["cantidad"]
            print(f"  {i}. {item['nombre']} | {item['color']} | {item['talla']} | x{item['cantidad']} | ${subtotal:,.0f}")
            i += 1
        print(f"TOTAL A PAGAR (sin la propina XD): ${self.calcular_total():,.0f}")

    def vaciar(self):
        self.items = [] 

    def esta_vacio(self): #sinohay items, devuelve TRUE ,FALSE si hay 
        return len(self.items) == 0

    def obtener_items(self): #copia de la listadeproductos para no modificar la original
        return list(self.items)
