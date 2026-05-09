LIMITE_GLOBAL = 80


def ingresar():

    return float(
        input("Ingrese temperatura: ")
    )


def validar(temp):

    if temp < 0:

        return False

    return True


def evaluar(temp):

    if temp > LIMITE_GLOBAL:

        return "ALERTA"

    return "NORMAL"


def mostrar(resultado):

    print("Estado:", resultado)


temp = ingresar()

if validar(temp):

    resultado = evaluar(temp)

    mostrar(resultado)

else:

    print("Temperatura inválida")