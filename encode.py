# Tabla de códigos según la frecuencia en el documento excel
tabla = {
    "0": " ",
    "10": "e",
    "110": "o",
    "1110": "a",
    "11110": "l",
    "111110": "s",
    "1111110": "n",
    "11111110": "r",
    "111111110": "i",
    "1111111110": "c",
    "11111111110": "m",
    "111111111110": "u",
    "1111111111110": "d",
    "11111111111110": "p",
    "111111111111110": "t",
    "1111111111111110": ",",
    "11111111111111110": "q",
    "111111111111111110": ".",
    "1111111111111111110": "b",
    "11111111111111111110": "g",
    "111111111111111111110": "y",
    "1111111111111111111110": "f",
    "11111111111111111111110": "v",
    "111111111111111111111110": "h",
    "1111111111111111111111110": "z",
    "11111111111111111111111110": "í",
    "111111111111111111111111110": "j",
    "1111111111111111111111111110": "á",
    "11111111111111111111111111110": "é",
    "11111111111111111111111111111": "ú"
}

# Invertimos la tabla para usar letra -> código
codigos = {v: k for k, v in tabla.items()}

# Mensaje a codificar
mensaje = """Lorem ipsum El dolor mismo es amado, la consecuencia de un amor del que nace el esfuerzo. 
Pero sucede que, para obtener algún beneficio, se soporta el trabajo y el dolor. 
Para evitar un mal mayor, a menudo tomamos decisiones difíciles. 
Quien evita el placer no lo hace porque odie la alegría, 
sino porque busca alcanzar algo más importante. 
Sin embargo, hay quienes, cegados por el deseo, 
no prevén las consecuencias y caen en el dolor y el sufrimiento 
que ellos mismos provocan."""

# Función para codificar
def encriptar(texto):
    texto = texto.lower()  # Convertimosn todo a minusculas para no hacer mas extrensa la tabla 
    resultado = ""
    for char in texto:
        if char in codigos:
            resultado += codigos[char]
        else:
            # Si no está en la tabla, se puede ignorar o poner un marcador
            resultado += "#"
    return resultado

# Codificar el mensaje
mensaje_codificado = encriptar(mensaje)
print("MENSAJE ENCRIPTADO:")
print(mensaje_codificado)
