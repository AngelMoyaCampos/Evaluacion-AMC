# Ángel Moya Campos Consumo de un coche

Km = float(input("Ingrese la cantidad de kilometros: "))
litros = float(input("Ingrese la cantidad de litros: "))
precio = float(input("Ingrese el precio del litro: "))

Consumo = Km/litros
Coste = litros*precio

print("Kilómetros recorridos: ", Km)
print("Litros consumidos: ", litros)
print("Precio del litro: ", precio)
print("Consumo: ", Consumo, " litros cada 100 kilómetros")
print("Coste del viaje: ", Coste)
