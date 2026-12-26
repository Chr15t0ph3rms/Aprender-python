#Ejercicios matemáticos-------------------------------------------------------
print("Calculadora básica")
num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))

suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2

print("Suma:", suma)
print("Resta:", resta)
print("Multiplicación:", multiplicacion)

if num2 != 0:
    division = num1 / num2
    print("División:", division)
else:
    print("Error: No se puede dividir entre cero.")
    
#iva---------------------------------------------------------------------------
    
precio = float(input("Introduce el precio del producto: "))
cantidad = int(input("Introduce la cantidad: "))

subtotal = precio * cantidad

iva = subtotal * 0.16

total = subtotal + iva

print(f"Subtotal: ${subtotal:.2f}")
print(f"IVA: ${iva:.2f}")
print(f"Total: ${total:.2f}")

#Horas-------------------------------------------------------------------------

horas = int(input("Introduce las horas: "))
minutos = int(input("Introduce los minutos: "))

if horas < 0:
    print("Error: Las horas no pueden ser negativas.")

elif minutos < 0:
    print("Error: Los minutos no pueden ser negativos.")

elif minutos >= 60:
    print("Error: Los minutos no pueden superar 59.")

elif horas == 0 and minutos == 0:
    print("El tiempo introducido es cero.")

else:
    total_minutos = (horas * 60) + minutos
    print("El total de minutos es:", total_minutos)