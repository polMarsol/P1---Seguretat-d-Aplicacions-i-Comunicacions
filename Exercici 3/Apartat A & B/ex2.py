import matplotlib.pyplot as plt
from collections import Counter
import random
import string

# Archivo de entrada
filename = "ex2_def.txt"

# Leer texto en minúsculas
with open(filename, "r", encoding="utf-8") as f:
    text = f.read().lower()

# Contar frecuencias
freq = Counter(text)
total_chars = sum(freq.values())

# Definir umbral y total de símbolos homófonos
umbral = 3.0  # % mínimo para entrar en homófonos
simbolos_totales = 40
simbolos_disponibles = list(map(str, range(10, 100)))
random.shuffle(simbolos_disponibles)

# Clasificación en homófonos y César
homofonos = {}
cesar = {}
desplazamiento = 3
alfabeto = string.ascii_lowercase  # solo a-z sin tildes

# Identificar letras que pasan el umbral
frecuentes = {
    char: (count / total_chars) * 100
    for char, count in freq.items()
    if char.isalpha() and (count / total_chars) * 100 >= umbral
}
peso_total = sum(frecuentes.values())

# Asignar símbolos homófonos proporcionalmente
for char, porcentaje in frecuentes.items():
    num_simbolos = max(2, round(simbolos_totales * (porcentaje / peso_total)))
    asignados = [simbolos_disponibles.pop() for _ in range(num_simbolos)]
    homofonos[char] = asignados

# Asignar César para el resto
for char, count in freq.items():
    if char.isalpha() and char not in homofonos:
        if char in alfabeto:
            nueva_pos = (alfabeto.index(char) + desplazamiento) % 26
            cesar[char] = alfabeto[nueva_pos]
        else:
            cesar[char] = char

# Guardar tabla de sustitución
with open("tabla_sustitucion.txt", "w", encoding="utf-8") as out:
    out.write("=== Homófonos (proporcional) ===\n")
    for k, v in homofonos.items():
        out.write(f"{k} -> {v}\n")
    out.write("\n=== César ===\n")
    for k, v in cesar.items():
        out.write(f"{k} -> {v}\n")

print("✅ Tabla de sustitución con pesos generada en 'tabla_sustitucion.txt'")

# ------------------------------
# CIFRAR TEXTO - HOMÓFONOS + CÉSAR
# ------------------------------
texto_cifrado = []
for char in text:
    if char.isalpha():
        if char in homofonos:
            simbolo = random.choice(homofonos[char])
            texto_cifrado.append(simbolo)
        elif char in cesar:
            texto_cifrado.append(cesar[char])
        else:
            texto_cifrado.append(char)
    else:
        texto_cifrado.append(char)

texto_cifrado_str = ' '.join(texto_cifrado)

with open("texto_cifrado.txt", "w", encoding="utf-8") as f_out:
    f_out.write(texto_cifrado_str)

print("✅ Texto cifrado con homófonos guardado en 'texto_cifrado.txt'")

# ------------------------------
# CIFRAR TEXTO - SOLO CÉSAR
# ------------------------------
texto_cifrado_cesar = []
for char in text:
    if char in alfabeto:  # solo letras a-z
        nueva_pos = (alfabeto.index(char) + desplazamiento) % 26
        texto_cifrado_cesar.append(alfabeto[nueva_pos])
    else:
        texto_cifrado_cesar.append(char)

with open("texto_cifrado_cesar.txt", "w", encoding="utf-8") as f_out:
    f_out.write(''.join(texto_cifrado_cesar))

print("✅ Texto cifrado con César simple guardado en 'texto_cifrado_cesar.txt'")

# ------------------------------
# HISTOGRAMAS COMPARATIVOS
# ------------------------------
freq_homofono = Counter(texto_cifrado)
freq_cesar = Counter(texto_cifrado_cesar)

plt.figure(figsize=(14,10))

plt.subplot(2,1,1)
plt.bar(freq_homofono.keys(), freq_homofono.values())
plt.title("Frecuencia de símbolos en el texto cifrado (Homófonos + César)")
plt.xlabel("Símbolos")
plt.ylabel("Frecuencia")
plt.xticks(rotation=90)

plt.subplot(2,1,2)
plt.bar(freq_cesar.keys(), freq_cesar.values(), color='orange')
plt.title("Frecuencia de símbolos en el texto cifrado (César simple)")
plt.xlabel("Símbolos")
plt.ylabel("Frecuencia")
plt.xticks(rotation=90)

plt.tight_layout()
plt.savefig("comparacion_histogramas.png", dpi=300)
plt.show()

print("📊 Comparación de histogramas guardada como 'comparacion_histogramas.png'")
