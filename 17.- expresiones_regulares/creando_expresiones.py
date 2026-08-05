import re
# detectanto un numero CABA y ocultandolo

text = "Hola rober, mi num es: +54 11 4331-2346"

pattern = r"\+\d{2}\s\d{2}\s\d{4}-\d{4}"

# El texto con el que se remplazara el patron
replacement = "[INFORMACION OCULTA]"

# reemplazar todas las apariciones del patron en la cadena de texto
new_text = re.sub(pattern, replacement, text)

# imprimir resultado
print("nuevo texto es = ", new_text)