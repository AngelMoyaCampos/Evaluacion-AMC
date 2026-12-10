#Ángel Moya Campos Gastos de envío

compra = float(input("Ingrese el importe de la compra: "))
premium = input("¿Es Cliente Premium? (S/N)")
if premium == "S":
    envio = 0
    print("Importe de la compra (€): ", compra)
    print("Gastos de envío: ", envio , " €")
    print("Total a pagar:", compra + envio)
elif premium == "N":
    if compra >= 50:
        envio = 0
    else:
        envio = 4.95
    print("Importe de la compra (€): ", compra)
    print("Gastos de envío: ", envio, " €")
    print("Total a pagar:", compra + envio)
else:
    print("Ha habido un error, inténtelo de nuevo")