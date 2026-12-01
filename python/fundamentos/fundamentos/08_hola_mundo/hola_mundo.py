# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# (tu código aquí)

print("Hola, mundo")


# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
# (tu código aquí)

print("Hola,", nombre)
# b) Usando +
# (tu código aquí)

print("Hola, " + nombre)


# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
# (tu código aquí)

print("Hola", numero)
# b) Usando +
# (tu código aquí)

print("Hola" + str(numero))
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
# (tu código aquí)

print("Me encanta comer {} e {}".format(comida1, comida2))
# b) Con f-string
# (tu código aquí)
print(f"Me encanta comer {comida1} e {comida2}")




# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)
print("Me encanta comer {comida.upper()} e {comida.lower()}")

# desafio extra:
# crear una lista con las letras separadas de la palabra
# parangaricutirimicuaro
# crear 4 variables con palabras utilizando las letras 
# de esta lista (utilizando posiciones)
# uniendolas en una frase final.

# ejemplo: acuario

letras = ['p', 'a', 'r', 'a', 'n', 'g', 'a', 'r', 'i', 'c', 'u', 't', 'i', 'm', 'i', 'c', 'u', 'a', 'r', 'o']

palabra1 = letras[13] + letras[8]
palabra2 = letras[5] + letras[1] + letras[11] + letras[19]
palabra3 = letras[11] + letras[19] + letras[13] + letras[1]
palabra4 = letras[1] + letras[5] + letras[10] + letras[1]

print(palabra1, palabra2, palabra3, palabra4)