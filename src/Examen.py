# Ejercicio 1.
# a) "Aforo completo"
#
# b) No cumple los requisitos, ya que todos los if tendrían que estar unidos en una sola
# sentencia para que el mensaje del else se mostrase correctamente.
#
# if disponibles == 0:
#     print("Aforo completo")
# elif disponibles < 5:
#     print("Últimas entradas disponibles")
# elif disponibles < 15
#     print("Quedan pocas entradas")
# else:
#     print("Disponibilidad normal")

# Ejercicio 2.
# a) A001, B002, C003
#
# b) Cuando se ejecuta "continue" el flujo del programa continúa con normalidad si la condición
# es True y "break" detiene el bloque por completo cuando la condición es True, y se sale
# del bloque para seguir en otro si hubiese, si no, terminaría el programa.
#
# c) A001, C003

# Ejercicio 3.
# a) Si introdujese CINE10 como código de descuento, saltaría el except y saldría en
# pantalla "el código debe ser un número entero" ya que el código introducido es un str
# y pide que se introduzca un int.
#
# La función se comporta de la siguiente manera, tendría que retornar un int, es decir,
# un número entero, por lo tanto, al pedir un "código de descuento" al usuario como podemos
# ver en la línea 'codigo = int(input("Código de descuento:")), si introducimos un valor
# no entero como un float o un str, la excepción atrapará el error mostrando un
# mensaje, y como está dentro de un bucle while, hasta que no introduzcamos un número
# entero, el programa continuará preguntando.
#
# b) Considero que no existen errores en el código

# Ejercicio 4.
# def pedir_cantidad() -> None:
#     cantidad: int | None = None
#
#     while cantidad is None
#         try:
#             cantidad = int(input("Introduce la cantidad de entradas: "))
#             if cantidad <= 0:
#                 print("Error: debes introducir un número positivo mayor de 0").
#         except ValueError:
#             print("Error: debes introducir un número entero.")
#         else:
#             print(cantidad)

# Ejercicio 5.
# def confirmar_reserva() -> bool:
#     MAX_INTENTOS: int = 3
#     confirmacion: bool = False
#     intentos: int = 0
#
#     for i in range(1, MAX_INTENTOS)
#         reserva: str = input("¿Confirmas la reserva? (s/n): "
#         if reserva == "S" or reserva == "s":
#             print("Has realizado la reserva")
#             confirmacion == True
#             break
#         elif reserva == "N" or reserva == "n":
#             print("No has realizado la reserva")
#             confirmacion == False
#             break
#         else:
#             print("Error: debes introducir s o n")
#             intentos = intentos + 1
#             if intentos == MAX_INTENTOS:
#                 print("Has agotado el máximo de intentos")
#                 confirmacion == False
#                 break
#     return confirmacion

# Ejercicio 6.
# Utilizaría Warning ya que son situaciones que requieren atención, es un aviso de que quedan
# menos de 5 entradas.

# Ejercicio 7.
# a) Step Over ya que no hay ningún bloque de código al que necesitemos entrar, como una condición
# o un bucle.
#
# b) recaudacion -= importe
#
# c) 60€ de recaudación

# Ejercicio 8.
# a) assert if disponibles < 0, "El número de entradas disponibles no puede ser negativo".
#
# b) Salta el mensaje de error al comprobar la condición, usamos assert cuando queremos comprobar una
# condición y sirve para lanzar un mensaje de error en caso de que el assert sea True
#
# c) Sí, ya que sigue evaluando una única condición.

# Ejercicio 9.
# a) A los programadores, sirve para que, cuando otros programadores miren tu código, sepan que
# hace cada función sin necesidad de leer el bloque, tambien de cuales son sus variables o incluso
# que retorna la función.
#
# b) #TODO "aquí iría lo que el programador realizaría en otra jornada"

# Ejercicio 10.
# def filtrar_referencias(referencias: list[str]) -> str
#     """
#     Función que filtra por código de referencia y solo devuelve los que sigan una
#     serie de requisitos
#
#     Args:
#         referencias: La lista con los códigos introducidos por el usuario.
#         codigo_referencia: La cadena resultante después del filtrado.
#
#     Returns:
#         Una cadena con los códigos que pasan el filtro.
#
#     Raises:
#         ValueError: Se han encontrado referencias de reservas vacías.
#     """
#     numero: int = 1
#     referencias: list[] = input().upper().strip()
#     for i in referencias
#         if referencias == "":
#             raises ValueError: ("Error: se han encontrado referencias de reservas vacías.
#         if referencias[i].startsWith(1,2,3,4,5,6,7,8,9,0)
#             if referencias[i].startsWith("ABCDEFGHIJKL")
#                 referencias[i].remove
#             else:
#                 codigo_referencia: list = "str(numero)" + ". " + referencias + "\n"
#                 numero = numero + 1
#     return codigo_referencia