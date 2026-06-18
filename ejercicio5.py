# Solicitar dos números
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

# Solicitar la operación
operacion = input("Ingrese la operación (+, -, *, /): ")

# Realizar la operación
if operacion == "+":
    resultado = num1 + num2
    print("La suma es:", resultado)
elif operacion == "-":
    resultado = num1 - num2
    print("La resta es:", resultado)
elif operacion == "*":
    resultado = num1 * num2
    print("La multiplicación es:", resultado)
elif operacion == "/":
 if num2 != 0:
        resultado = num1 / num2
        print("La división es:", resultado)
 else:
        print("Error: No se puede dividir entre cero.")
else:
    print("Operación no válida.")