'''
1. Creamos funciones específicas para cada operación matemática (sumar, restar, multiplicar, dividir)
'''
def sumar(a, b):
	return a + b
def restar(a, b):
	return a - b
def multiplicar(a, b):
	return a * b
def dividir(a, b):
	if b == 0:
		raise ValueError("No se puede dividir por cero.")
	return a / b

'''
3. Agrupamos todo en una función principal llamada calculadora(), que actúa como interfaz interactiva con el usuario.

'''
# Menú interactivo
def calculadora():
	print("\n--- CALCULADORA PYTHON ---")
	a = float(input("Primer número: "))
	b = float(input("Segundo número: "))
	print("1) Sumar 2) Restar 3) Multiplicar 4) Dividir")
	opcion = input("Elije (1-4): ")
	'''
	2. Incluimos control de errores con try-except para evitar que el programa se rompa si el usuario comete un error (por ejemplo, dividir por cero).

	'''
	try:
		if opcion == '1': resultado = sumar(a, b)
		elif opcion == '2': resultado = restar(a, b)
		elif opcion == '3': resultado = multiplicar(a, b)
		elif opcion == '4': resultado = dividir(a, b)
		else:
			print("Opción inválida.")
			return
		print(f"Resultado: {resultado}")
	except ValueError as e:
		print(f"Error: {e}")

'''
4. Usamos if __name__ == '__main__' para que el programa se ejecute solo si lo ejecutamos directamente (buena práctica en Python)

'''
if __name__ == '__main__':
	calculadora()