#depende de carrito
#clasepadre usuario y 2hijas:cliente y adminisitrador
from carrito import Carrito

class Usuario:

    def __init__(self, id_usuario, nombre, documento, correo, contraseña, rol):
        self.id_usuario =id_usuario
        self.nombre =nombre
        self.documento= documento
        self.correo =correo
        self.contraseña =contraseña
        self.rol =rol

    def mostrar_info(self):
        print(f"{self.nombre} | Doc:{self.documento} | {self.correo} | Rol:{self.rol}")

    def to_dict(self):
        return {
            "id_usuario":self.id_usuario,
            "nombre":self.nombre,
            "documento":self.documento,
            "correo":self.correo,
            "contraseña":self.contraseña,
            "rol":self.rol
        }

class Cliente(Usuario):

    def __init__(self, id_usuario, nombre, documento, correo, contraseña):
        super().__init__(id_usuario, nombre, documento, correo, contraseña, "cliente")
        self.carrito = Carrito()


class Administrador(Usuario):
    def __init__(self, id_usuario, nombre, documento, correo, contraseña):
        super().__init__(id_usuario, nombre, documento, correo, contraseña, "admin")
