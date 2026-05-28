#controla menus,login,registroyconecta todas las clases
from prenda import Prenda
from stock import Stock
from movimiento_stock import EntradaStock, SalidaStock, DevolucionStock, AjusteStock
from usuario import Cliente, Administrador
from compra import Compra
from pago import PagoEfectivo, PagoTransferencia, PagoTarjeta, PagoPSE
from validaciones import pedir_texto, pedir_entero, pedir_float, pedir_opcion, validar_correo, validar_documento, validar_contraseña, pedir_nombre
from repositorio_json import leer_json, escribir_json, agregar_registro
from datos_iniciales import cargar_prendas_iniciales, cargar_admin_inicial


class StyleMindApp:
    def __init__(self):
        self.stock = Stock() #creaelstock vacio 
        self.stock.cargar_stock() #cargalasprendas desde json
        self.usuario_actual = None #nohayusuarios logeados
        cargar_prendas_iniciales(self.stock)
        cargar_admin_inicial()

    def ejecutar(self):
        print("   Bienvenido a StyleMind!")
        print("   La tienda con las prendas mas mela de la arenosa :D")

        while True:
            print("\nMenu principal:")
            print(" 1.Iniciar sesion")
            print(" 2.Registrarse")
            print(" 3.Recuperar contraseña")
            print(" 4.Salir")

            opcion = pedir_opcion("Ingresa una opcion:", ["1","2","3","4"])
            if opcion =="1":
                self.login()
            elif opcion =="2":
                self.registrar()
            elif opcion =="3":
                self.restablecer_contraseña()
            elif opcion =="4":
                print("Chau papu!")
                break


#LOGINNNNNNN (OPCION 1)
    def login(self):
        print("\nIniciar sesion")
        documento = pedir_texto("Documento: ")  #viene de validacion
        contraseña = pedir_texto("Contraseña: ") #viene de validacion
        usuarios = leer_json("usuarios.json")  #lee usuarios.json 
        for u in usuarios:  #recorre cada usuario
            if u["documento"] ==documento and u["contraseña"] ==contraseña: 
                if u["rol"] == "admin": #sies admin crea un objeto ADMINISTRADOR CON DATOS JSON
                    self.usuario_actual = Administrador(u["id_usuario"], u["nombre"],
                                                        u["documento"], u["correo"], u["contraseña"])
                else:
                    self.usuario_actual = Cliente(u["id_usuario"], u["nombre"], #LO MISMO PERO CON CLIENTE
                                                   u["documento"], u["correo"], u["contraseña"])
                print(f"Bienvenido {self.usuario_actual.nombre}!")

                if self.usuario_actual.rol =="admin": # si es admin, abre lasopciones del admin
                    self.menu_administrador()
                else:
                    self.menu_cliente()
                return
        print("Documento o contraseña incorrectos :/")



#REGISTRAR(OPCION2)
    def registrar(self):
        print("\nRegistro de cliente")
        nombre = pedir_nombre("Nombre completo: ") #validacion

        while True:
            documento = pedir_texto("Documento: ") #validacion
            if not validar_documento(documento):
                print("El documento debe tener minimo 5 digitos.")
                continue
            usuarios = leer_json("usuarios.json") 
            existe = False 
            for u in usuarios:
                if u["documento"] ==documento:
                    existe = True 
                    break
            if existe:
                print("Ya existe un usuario con ese documento 0_0.")
                continue
            break

        while True:
            correo = pedir_texto("Correo: ")
            if not validar_correo(correo):
                print("Ingresa un correo valido .__.")
                continue
            usuarios = leer_json("usuarios.json")
            existe = False
            for u in usuarios:
                if u["correo"] ==correo:
                    existe = True
                    break
            if existe:
                print("Ya existe un usuario con ese correo o____o")
                continue
            break

        while True:
            contraseña = pedir_texto("Contraseña (minimo 4 caracteres): ")
            if validar_contraseña(contraseña):
                break
            print("La contraseña debe tener al menos 4 caracteres.")

        usuarios = leer_json("usuarios.json") 
        nuevo_id = len(usuarios) + 1
        cliente = Cliente(nuevo_id, nombre, documento, correo, contraseña) #creaobjeto CLIENTE con los datos que el usuario acaba de registrar en defregistrar
        agregar_registro("usuarios.json", cliente.to_dict()) #convierte a diccionario y lo agrega a json
        print(f"Registro exitoso! Bienvenido {nombre}.")

#RESTABLECER CONTRASEÑA
    def restablecer_contraseña(self):
        print("\nRecuperar contraseña")
        dato = pedir_texto("Ingresa tu documento o correo: ")
        usuarios = leer_json("usuarios.json") #leetodos los ususarios que hay
        i = 0
        for u in usuarios: #recorre todos los usuarios
            if u["documento"] ==dato or u["correo"] == dato:
                print(f"Usuario encontrado: {u['nombre']}")
                while True:
                    nueva = pedir_texto("Nueva contraseña(minimo 4 caracteres): ")
                    if validar_contraseña(nueva): #pideunanuevacontraseña , no sale del loop hasta que tenga min 4 caracteres
                        break
                    print("La contraseña debe tener al menos 4 caracteres.")
                usuarios[i]["contraseña"] = nueva 
                escribir_json("usuarios.json", usuarios) #modifica la contraseña , por eso no ponemos agregar_registro
                print("Contraseña actualizada exitosamente.")
                return
            i += 1 
        print("No se encontro un usuario con ese dato.")


#------------------------------------MENUCLIENTE--------------------------
    def menu_cliente(self):
        while True:
            print(f"\nMenu cliente - {self.usuario_actual.nombre}:")
            print(" 1. Ver productos")
            print(" 2. Agregar al carrito")
            print(" 3. Ver carrito")
            print(" 4. Eliminar del carrito")
            print(" 5. Confirmar compra")
            print(" 6. Mi historial de compras")
            print(" 7. Cerrar sesion")
            opcion = pedir_opcion("Ingresa una opcion: ", ["1", "2", "3", "4", "5", "6", "7"])

            if opcion =="1":
                print("\nProductos disponibles:")
                self.stock.listar_disponibles() #stock mayor que 0 unidades (archivo stock) JSON
            elif opcion =="2":
                self.agregar_al_carrito()
            elif opcion =="3":
                print("\nTu carrito:")
                self.usuario_actual.carrito.mostrar_carrito()
            elif opcion =="4":
                self.eliminar_del_carrito()
            elif opcion =="5":
                self.confirmar_compra()
            elif opcion =="6":
                self.ver_historial_cliente()
            elif opcion =="7":
                self.usuario_actual = None
                print("Sesion cerrada.")
                break

#OPCION2  AGREGAR AL CARRITO

    def agregar_al_carrito(self):
        print("\nProductos disponibles:")
        self.stock.listar_disponibles() #MUESTRASTOCK
        id_prenda = pedir_entero("ID de la prenda que deseas: ")
        prenda = self.stock.buscar_prenda(id_prenda)
        if prenda is None:
            print("Prenda no encontrada.")
            return
        cantidad = pedir_entero("Cantidad: ")
        if not self.stock.verificar_disponibilidad(id_prenda, cantidad): #sinohaystock
            print(f"Stock insuficiente. Solo hay {prenda.cantidad} unidades.") 
            return
        self.usuario_actual.carrito.agregar_producto(prenda, cantidad) #si hay, agrega al carrito la cantidad 

#OPCION4 ELIMINAR DEL CARRITO

    def eliminar_del_carrito(self):
        if self.usuario_actual.carrito.esta_vacio(): 
            print("El carrito esta vacio.")
            return
        print("\nTu carrito:")
        self.usuario_actual.carrito.mostrar_carrito()
        id_prenda = pedir_entero("ID de la prenda a eliminar: ")
        self.usuario_actual.carrito.eliminar_producto(id_prenda)

    def confirmar_compra(self):
        if self.usuario_actual.carrito.esta_vacio():
            print("El carrito esta vacio. Agrega productos antes de comprar.:D")
            return
        print("\nResumen de tu carrito:")
        self.usuario_actual.carrito.mostrar_carrito()
        for item in self.usuario_actual.carrito.obtener_items():
            if not self.stock.verificar_disponibilidad(item["id_prenda"], item["cantidad"]):#VALIDASTOCL
                prenda = self.stock.buscar_prenda(item["id_prenda"])
                stock_actual = prenda.cantidad if prenda else 0
                print(f" Stock insuficiente para {item['nombre']}:( Tenemos disponible: {stock_actual}") #VALIDA
                return

        confirmacion = pedir_opcion("Confirmas la compra? (1. yees / 2. no ): ", ["1", "2"])
        if confirmacion =="2":
            print("Compra cancelada :((")
            return

        metodo_pago = self.seleccionar_metodo_pago()
        if metodo_pago is None:
            return

        total = self.usuario_actual.carrito.calcular_total()
        metodo_pago.procesar_pago(total) #POLIMORFISMO

        compras = leer_json("compras.json")
        id_compra = len(compras) + 1 #PUEDENHABER VARIAS COMPRAS

        items_compra = self.usuario_actual.carrito.obtener_items()
        compra = Compra(
            id_compra,
            self.usuario_actual.documento,
            items_compra,
            total,
            metodo_pago.tipo
        )

        movimientos = leer_json("movimientos.json")
        id_mov = len(movimientos) + 1

        for item in items_compra:
            salida = SalidaStock(id_mov, item["id_prenda"], item["cantidad"]) #MOVIMIENTO_STOCK
            salida.aplicar(self.stock)
            agregar_registro("movimientos.json", salida.to_dict()) #GUARDAELMOVIMIENTO EN JSON
            id_mov += 1
    
        agregar_registro("compras.json", compra.to_dict()) #GUARDALACOMPRA
        pagos = leer_json("pagos.json")
        id_pago = len(pagos) + 1
        pago_dict = metodo_pago.to_dict(id_pago, id_compra, total)

        agregar_registro("pagos.json", pago_dict)
        compra.generar_resumen()
        self.usuario_actual.carrito.vaciar()

    def seleccionar_metodo_pago(self):
        print("\nMetodos de pago:")
        print(" 1.Efectivo")
        print(" 2.Transferencia")
        print(" 3.Tarjeta")
        print(" 4.PSE")

        opcion = pedir_opcion("Selecciona un metodo: ", ["1","2","3","4"])

        if opcion =="1":
            return PagoEfectivo()
        elif opcion =="2":
            return PagoTransferencia()
        elif opcion == "3":
            return PagoTarjeta()
        elif opcion == "4":
            return PagoPSE()

    def ver_historial_cliente(self):
        compras = leer_json("compras.json")
        mis_compras = [] #CREAUNALISTADE COMPRAS VACIA
        for c in compras:
            if c["documento_usuario"] ==self.usuario_actual.documento:
                mis_compras.append(c) #COMPARALAS COMPRAS HECHAS POR EL USUARIO LOGEADO
        if len(mis_compras) ==0:
            print(" No tienes compras registradas.")
            return
        print(f"\nHistorial de compras de {self.usuario_actual.nombre}:")

        for c in mis_compras: 
            compra = Compra(c["id_compra"], c["documento_usuario"],
                            c["productos"], c["total"], c["metodo_pago"])
            compra.fecha = c["fecha"]
            compra.generar_resumen()

#-------------MENU ADMIN-----------------------
#        
    def menu_administrador(self):
        while True:
            print(f"\nMenu administrador - {self.usuario_actual.nombre}:")
            print(" 1.Ver inventario")
            print(" 2.Agregar nueva prenda")
            print(" 3.Entrada de mercancia")
            print(" 4.Devolucion de producto")
            print(" 5.Ajuste de inventario")
            print(" 6.Ver movimientos de stock")
            print(" 7.Ver historial de compras")
            print(" 8.Cerrar sesion")

            opcion = pedir_opcion("Ingresa una opcion: ", ["1","2","3","4","5","6","7","8"])

            if opcion =="1":
                print("\nInventario completo:")
                self.stock.listar_prendas()

            elif opcion =="2":
                self.admin_agregar_prenda()

            elif opcion =="3":
                self.admin_entrada_stock()

            elif opcion =="4":
                self.admin_devolucion()

            elif opcion =="5":
                self.admin_ajuste()

            elif opcion =="6":
                self.ver_movimientos()

            elif opcion =="7":
                self.ver_historial_general()

            elif opcion =="8":
                self.usuario_actual = None
                print("Sesion cerrada.")
                break

#OPCION2 AGREGARPRENDA

    def admin_agregar_prenda(self):
        print("\nAgregar nueva prenda")
        nombre = pedir_texto("Nombre de la prenda: ")

        print("Tipos: camisa, pantalon, chaqueta")
        tipo = pedir_texto("Tipo: ")

        print("Colores: negro, beige, blanco, azul, verde bosque")
        color = pedir_texto("Color: ")

        print("Tallas: S, M, L, XL")
        talla = pedir_texto("Talla: ")

        precio = pedir_float("Precio: ")

        cantidad = pedir_entero("Cantidad inicial: ")

        nuevo_id = self.stock.generar_id()

        prenda = Prenda(nuevo_id, nombre, tipo, color, talla, precio, cantidad)
        self.stock.agregar_prenda(prenda)

        movimientos = leer_json("movimientos.json")
        id_mov = len(movimientos) + 1
        entrada = EntradaStock(id_mov, nuevo_id, cantidad)
        agregar_registro("movimientos.json", entrada.to_dict())
        print(f"Prenda agregada con ID [{nuevo_id}].")
        prenda.mostrar_info()

#OPCION3 INGRESAR MERCANCIA
    def admin_entrada_stock(self):
        print("\nEntrada de mercancia")
        self.stock.listar_prendas()
        id_prenda = pedir_entero("ID de la prenda: ")
        prenda = self.stock.buscar_prenda(id_prenda)

        if prenda is None:
            print("Prenda no encontrada.")
            return
        
        cantidad = pedir_entero("Cantidad a ingresar: ")
        movimientos = leer_json("movimientos.json")
        id_mov = len(movimientos) + 1 

        entrada = EntradaStock(id_mov, id_prenda, cantidad)
        resultado = entrada.aplicar(self.stock)  #APLICARSUMA LAS CANTIDADES DE INGRESO POR EL ADMIN AL STOCK
        if resultado:
            agregar_registro("movimientos.json", entrada.to_dict())


#OPCION4 DEVOLUCIONES
    def admin_devolucion(self):
        print("\nDevolucion de producto")
        self.stock.listar_prendas()
        id_prenda = pedir_entero("ID de la prenda a devolver: ")
        prenda = self.stock.buscar_prenda(id_prenda)

        if prenda is None:
            print("Prenda no encontrada.")
            return

        cantidad = pedir_entero("Cantidad devuelta: ")
        movimientos = leer_json("movimientos.json")
        id_mov = len(movimientos) + 1
        devolucion = DevolucionStock(id_mov, id_prenda, cantidad)
        resultado = devolucion.aplicar(self.stock) 
        if resultado:
            agregar_registro("movimientos.json", devolucion.to_dict())


#OPCION5 AJUSTE DE INV
    def admin_ajuste(self):
        print("\nAjuste de inventario")
        self.stock.listar_prendas()
        id_prenda = pedir_entero("ID de la prenda: ")
        prenda = self.stock.buscar_prenda(id_prenda)

        if prenda is None:
            print("  Prenda no encontrada.")
            return
        print(f"  Stock actual de {prenda.nombre}: {prenda.cantidad}")
        cantidad = pedir_entero("Nueva cantidad: ")
        movimientos = leer_json("movimientos.json")
        id_mov = len(movimientos) + 1
        ajuste = AjusteStock(id_mov, id_prenda, cantidad)
        resultado = ajuste.aplicar(self.stock)
        if resultado:
            agregar_registro("movimientos.json", ajuste.to_dict()) #LO GUARDA EN JSON COMO DICCIONARIO POR EL TO.DICT



#OPCION6 VERMOVIMIENTOS
    def ver_movimientos(self):
        movimientos = leer_json("movimientos.json")
        if len(movimientos) == 0:
            print("  No hay movimientos registrados.")
            return
        print("\nMovimientos de inventario:")
        for m in movimientos: #RECORRE TODOS LOS MOVIMIENTOS
            print(f"[{m['id_movimiento']}] {m['tipo'].upper()} | Prenda [{m['id_prenda']}] | Cant: {m['cantidad']} | {m['fecha']}")


#OPCION7 VER HISTORIAL
    def ver_historial_general(self):
        compras = leer_json("compras.json") #leetodas las compras sin filtro 
        if len(compras) ==0:
            print("No hay compras registradas.")
            return
        print("\nHistorial general de compras:")
        for c in compras: 
            compra = Compra(c["id_compra"], c["documento_usuario"],
                            c["productos"], c["total"], c["metodo_pago"])
            compra.fecha = c["fecha"]
            compra.generar_resumen()