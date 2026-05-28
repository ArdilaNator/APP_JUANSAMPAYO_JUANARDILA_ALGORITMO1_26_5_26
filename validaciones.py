#funcionespara validar loque el usuarioescribaenla terminal
#nodepende de nadie. 
def pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip() #elstrip eliminaespacios en blanco 
        if valor != "":
            return valor #sielusuario escribe algo , lo retorna y sale de la funcion
        print("este campo no puede estar vacio.")

def pedir_nombre(mensaje): #añadimos esto para que en nombre solo se permitatipo texto
    while True:
        valor = input(mensaje).strip()
        if valor =="":
            print("este campo no puede estar vacio.")
            continue
        if valor.replace(" ", "").isalpha(): #replacequita los espacios y isalpha verificaque solosean letras
            return valor
        print("el nombre solo puede contener letras.")

def pedir_entero(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit() and int(valor) > 0: #isdigit verificaquesea solo numeros(niletrasnisimbolos)
            return int(valor)               #convierte aun numero.verificaqueseamayor a 0 
        print("ingresa un numero entero positivo.")


def pedir_float(mensaje): #numero decimal. precios
    while True:
        valor = input(mensaje).strip()
        try: #intenta convertirendecimal 
            numero = float(valor)
            if numero > 0:
                return numero
            print("el valor debe ser mayor a 0.")
        except ValueError: #sielusuarioescribio letras,atrapa el error
            print("ingresa un numero valido.")


def pedir_opcion(mensaje, opciones_validas):
    while True:
        valor = input(mensaje).strip()
        if valor in opciones_validas: #sielusuario escribe unaopcion valida(1,2,3)
            return valor
        print(f"opcion no valida. opciones: {', '.join(opciones_validas)}")


def validar_correo(correo):
    return "@" in correo and "." in correo


def validar_documento(documento):
    return documento.isdigit() and len(documento) >= 5 #solonumeros y tiene igualo mas de 5 caracteres


def validar_contraseña(contraseña):
    return len(contraseña) >= 4 #lacontraseña tiene minimo 4 caracteres
