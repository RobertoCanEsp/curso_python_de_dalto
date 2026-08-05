import re

# La cadena en la que se buscara los patrones
text = "La fecha es 26/06/2021 y el telefono es +1-555-555-5555"

# el patron a buscar
patter = r"\d{2}/\d{2}/\d{4}"

# El texto con el que se remplazara el patron
replacement = "[FECHA OCULTA]"

# reemplazar todas las apariciones del patron en la cadena de texto

new_text = re.sub(patter, replacement, text)

# imprimir resultado
print("nuevo texto es = ", new_text)