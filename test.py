print("Hola Mundo")
''''"multi linea'''
#comentario lineal#
#variable es una asignacion de memoria#
#permite almacenar cualquier tipo de dato#
eadad = 39
#tipos de datos primitivos#
#STR = string = cadena de texto#
#INT = entero = numeros enteros#
#FLOAT = flotante = numeros decimales#
#BOOL = booleano = verdadero o falso#
#COMPLEX = complejo = numeros complejos

nombre = "Luis"
edad = 10
altura = 1.60
esMayorDeEdad = True

#entrada y salida de datos#
print("Mi nombre es: " + nombre + " y mi edad es: " + str(edad))
anoNacimiento = int (input ("cuál es tu año de nacimiento? "))
print (anoNacimiento)
print(type(anoNacimiento))

#convertir tipo de datos#
resultado = 2 + 3
print(resultado)
division = 7 // 2
print(division)

resto = 7 % 2
print(resto)

#Epradores logicos y operadores racionales#
result = 5 > 3
print(result)

''' para que se cumpla el and se necesita dos condiones verdaderas'''
Licencia = True
not (edad >= 18 and Licencia)

#condicionales#
puntuacion = int(input("ingrese una nota (0-10)"))
if puntuacion >=9:
    print("Muy bien")
elif puntuacion >= 5:
    print("la proxima sera mejor")
else:

    print("desaprobado")
#for di yo quiero mostrar los 10 primenros numeros genero una secuencia#
'''range(stop) 
range(start, stop) 2, 11
range(start, stop, step) 2, 11, 2'''

''' como declarar un bucle de repeticion con un for'''
print("bucle for")
for i in range(2, 11, 2):
    print(i)
print("bucle break")
for i in range(1, 11):
    if i == 5:
        continue
    print(i)
#buclewhile Faltó#
print("bucle while")
i = 2
while i < 11:
    print(i)
    i = i + 2

