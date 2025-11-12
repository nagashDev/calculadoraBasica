# Autor: Edison Medrano
# Version mejorada
# calculadora.py
# Script básico para operaciones matemáticas

def calculadora():
    """Calculadora básica mejorada."""
    
    # Solicitar datos al usuario
    num1 = float(input("Primer número: "))
    num2 = float(input("Segundo número: "))
    operacion = input("Operación (+, -, *, /): ")
    
    # Realizar la operación
    if operacion == '+':
        resultado = num1 + num2
    elif operacion == '-':
        resultado = num1 - num2
    elif operacion == '*':
        resultado = num1 * num2
    elif operacion == '/':
        if num2 == 0:
            print("Error: No se puede dividir por cero")
            return
        resultado = num1 / num2
    else:
        print("Error: Operación no válida")
        return
    
    # Mostrar resultado
    print(f"Resultado: {resultado}")

# Ejecutar calculadora
calculadora()