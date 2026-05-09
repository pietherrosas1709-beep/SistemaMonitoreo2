LIMITE_GLOBAL = 80


def validar_temperatura(temp):

    if temp < 0:

        print("Error: valor inválido")

        return False

    return True


def evaluar_temperatura(temp):

    if temp > LIMITE_GLOBAL:

        return "ALERTA"

    return "NORMAL"


temp = float(input("Ingrese temperatura: "))

if validar_temperatura(temp):

    estado = evaluar_temperatura(temp)

    print("Estado:", estado)
    