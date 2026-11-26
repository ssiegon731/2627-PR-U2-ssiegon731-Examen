# Prueba Escrita - UD 2: Reservas cine
 
## 1. Prioridad de mensajes *(RA3.a)*
 
Queremos mostrar un único aviso dependiendo del número de entradas disponibles en el cine, siguiendo este orden de prioridad:
 
- Si no quedan entradas, mostrar **"Aforo completo"**.
- Si quedan menos de 5 entradas, mostrar **"Últimas entradas disponibles"**.
- Si quedan menos de 15 entradas, mostrar **"Quedan pocas entradas"**.
- En cualquier otro caso, mostrar **"Disponibilidad normal"**.
Un programador ha escrito el siguiente código:
 
```python
if disponibles == 0:
    print("Aforo completo")
 
if disponibles < 5:
    print("Últimas entradas disponibles")
 
if disponibles < 15:
    print("Quedan pocas entradas")
else:
    print("Disponibilidad normal")
```
 
**Responde:**
 
a) ¿Qué salida mostraría si **disponibles** vale **0**?
 
b) Explica si el código cumple los requisitos. Si detectas algún error, corrígelo para que se muestre únicamente el mensaje correspondiente a la situación de mayor prioridad.
 
---
 
## 2. Sentencias de salto *(RA3.c)*
 
Observa el siguiente código:
 
```python
for referencia in ["A001", "B002", "C003", "D004"]:
    if referencia == "B002":
        continue
    if referencia == "D004":
        break
    print(referencia)
```
 
**Responde:**
 
a) ¿Qué referencias se mostrarán por pantalla?
 
b) Explica qué sucede cuando se ejecuta **continue** y qué sucede cuando se ejecuta **break**.
 
c) Si sustituyéramos **continue** por **break** en la primera condición, ¿qué referencias se mostrarían?
 
---
 
## 3. Control de excepciones *(RA3.d)*
 
Se ha incorporado al programa de reservas de cine una nueva función llamada **pedir_codigo_descuento()**, cuya finalidad es solicitar un código de descuento numérico hasta que el usuario introduzca un número entero válido.
 
Observa el código:
 
```python
def pedir_codigo_descuento() -> int:
    codigo: int | None = None
 
    try:
        while codigo is None:
            codigo = int(input("Código de descuento: "))
    except ValueError:
        print("Error: el código debe ser un número entero.")
 
    return codigo
```
 
**Responde:**
 
a) ¿Qué ocurre si el usuario introduce **"CINE10"** cuando se le solicita el código de descuento? Explica cómo se comporta la función.
 
b) ¿Consideras que existe algún error en el código? En caso afirmativo, explica cuál es y corrígelo para que la función cumpla los requisitos que se pretendían.
 
---
 
## 4. Validación de cantidades *(RA3.a, RA3.d)*
 
Modifica la función `pedir_cantidad()` para que únicamente acepte **números enteros positivos mayores que cero**.
 
- Si el usuario introduce un número entero positivo, la función devolverá ese número.
- Si introduce cero o un número negativo, mostrará un mensaje de error y volverá a solicitar la cantidad.
- Si introduce un valor que no pueda convertirse a entero, mostrará un mensaje de error y se repetirá la solicitud.
- El proceso continuará hasta que se introduzca una cantidad válida.
- Será obligatorio utilizar la cláusula **else** de la estructura **try-except** para gestionar los valores que se hayan convertido correctamente a entero.
---
 
## 5. Confirmación de una reserva *(RA3.a, RA3.b, RA3.c)*
 
Escribe la función **confirmar_reserva()**, que pregunta al usuario si desea confirmar una reserva mediante el mensaje **"¿Confirmas la reserva? (s/n): "**.
 
- Usa un bucle **for** para darle un máximo de tres intentos.
- Si el usuario responde **"s"** o **"n"**, el bucle deberá finalizar inmediatamente, aunque todavía queden intentos disponibles.
- Si introduce una respuesta diferente, mostrará un mensaje de error.
- Se considerarán válidas respuestas como `"s"`, `"S"`, `" s "`, `" N"` o `"n "`, entre otras.
- La función devolverá **True** si el usuario responde **"s"** y **False** si responde **"n"** o agota los tres intentos.
---
 
## 6. Registro de eventos *(RA3.f)*
 
Queremos registrar información del programa para facilitar la detección de problemas.
 
Recuerda los niveles de logging:
 
- DEBUG: información detallada para depuración.
- INFO: operaciones realizadas normalmente.
- WARNING: situaciones que requieren atención.
- ERROR: errores durante la ejecución.
Queremos registrar un aviso cuando, después de realizar una reserva, queden menos de 5 entradas disponibles.
 
**Pregunta:**
 
¿Qué nivel utilizarías y por qué? Escribe el código necesario dentro de la función **reservar_entradas()**, utilizando las variables **disponibles** y **cantidad**. Indica después de qué instrucción lo incluirías.
 
Ejemplo de sintaxis: **logging.nivel("Mensaje: %d", variable)**
 
---
 
## 7. Prueba y depuración de programas *(RA3.f)*
 
Se ha realizado una modificación en la función **cancelar_entradas**. Durante las pruebas del programa hemos detectado que, al cancelar entradas, la recaudación no se actualiza correctamente.
 
Sabemos que la función **calcular_importe()** funciona correctamente y hemos colocado un punto de ruptura en la primera línea del siguiente fragmento:
 
```python
    importe: float = calcular_importe(cantidad)  # Breakpoint
    ocupadas -= cantidad
    recaudacion += importe
 
    print(f"Cancelación realizada: {cantidad} entradas.")
    print(f"Importe devuelto: {importe:.2f} €")
 
    return ocupadas, recaudacion
```
 
**Responde:**
 
a) Durante la depuración del programa, al detenerse la ejecución en el *breakpoint*, ¿qué opción utilizarías para ejecutar: **Step Into**, **Step Over** o **Step Out**? ¿Por qué?
 
b) Identifica el error y escribe la instrucción corregida.
 
c) Una vez corregido el error, queremos comprobar que la cancelación funciona correctamente. Si antes de cancelar 2 entradas la recaudación es de 75 € y cada entrada cuesta 7,50 €, ¿qué valor debería tener la recaudación después de la cancelación?
 
---
 
## 8. Aserciones *(RA3.i)*
 
Durante el desarrollo del programa queremos comprobar que la variable **disponibles** nunca tenga un valor negativo.
 
**Responde:**
 
a) Escribe una instrucción **assert** que compruebe esta condición e incluya el mensaje **"El número de entradas disponibles no puede ser negativo"**.
 
b) ¿Qué sucede si **disponibles** vale -3 al ejecutarse esa instrucción? ¿Cuándo usamos **assert** a nivel de código y para qué?
 
c) ¿Utilizarías **assert** para detectar si un usuario introduce una cantidad de entradas negativa o igual a cero? Justifica tu respuesta.
 
---
 
## 9. Documentación y mantenimiento del código *(RA3.g)*
 
a) ¿A quién va dirigida principalmente la documentación técnica del código: al usuario final o a los programadores? Explica brevemente para qué sirve.
 
b) Si un programador quiere dejar anotada en el código una tarea pendiente para realizarla en otra jornada de trabajo, ¿cómo lo haría? Escribe un ejemplo en Python.
 
---
 
## 10. Filtrado de referencias de reservas *(RA3.a, RA3.b, RA3.g, RA3.h)*
 
Desarrolla una función llamada **filtrar_referencias** que reciba una lista de cadenas de caracteres con las referencias de las entradas vendidas durante el día y devuelva una única cadena con las referencias que cumplan las siguientes condiciones:
 
- Su primer carácter no puede ser un número. Además debe ser alfabéticamente anterior a **"M"**.
- Las referencias seleccionadas aparecerán numeradas desde el 1, cada una en una línea diferente.
- Si encuentra una referencia vacía (`""`), deberá lanzar una excepción **ValueError** con un mensaje de error **"Error: se han encontrado referencias de reservas vacías"**.
- La función deberá devolver la cadena resultante, sin imprimirla.
- Incluye las **anotaciones de tipos** y la **documentación técnica** de la función mediante un docstring.
**Ejemplo de entrada (suponemos que todas las referencias están en mayúsculas):**
 
```python
["12354", "XT156", "AT555", "05RRR", "L4059", "R0001", "B0002"]
```
 
**Cadena que debe devolver:**
 
```text
1. AT555
2. L4059
3. B0002
```
