#Ángel Moya Campos Contraseña con tres intentos

Contraseña = "python2026"
i = 1

for i in range(3):
    intento = input("Ingresa la contraseña ")
    if intento == Contraseña:
        print("Acceso concedido en", i + 1, "intento(s)")
        break
    else:
        i = i + 1
        if i < 3:
            print("Contraseña incorrecta, te queda(n)", 3 - i, "intento(s)")
        else:
            print("Contraseña incorrecta")
            print("Cuenta bloqueada")

