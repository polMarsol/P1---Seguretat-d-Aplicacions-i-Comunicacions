from collections import Counter
import re

# Texto cifrado
texto_cifrado = """Rgarzcwl rCXofTdvauj (RafNDdYtyku, 25 Jo UpThnh Kn 1999) QVt CGwpOFKj WnL toD uHQ lhxZsyaC La0l scL1ne, Vq Fui lCxedD WGfwHOg2UcBl c QGKpL ph3ycCl eEtqk."""

# Quitar todo lo que no sean letras
solo_letras = re.sub(r'[^a-zA-Z]', '', texto_cifrado)

# Contar frecuencia
contador = Counter(solo_letras.lower())

# Total de letras
total = sum(contador.values())

# Calcular frecuencias relativas
frecuencias = [(letra, contador[letra], contador[letra]/total*100) for letra in contador]

# Ordenar por frecuencia descendente
frecuencias.sort(key=lambda x: x[1], reverse=True)

# Guardar en un archivo txt
with open("frecuencia.txt", "w", encoding="utf-8") as f:
    f.write("Letra | Frecuencia absoluta | Frecuencia relativa (%)\n")
    f.write("-"*50 + "\n")
    for letra, abs_val, rel_val in frecuencias:
        f.write(f"{letra} | {abs_val} | {rel_val:.2f}%\n")

print("Análisis de frecuencia guardado en 'frecuencia.txt'")


def descifrar_cesar(texto, desplazamiento):
    resultado = ""
    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            resultado += chr((ord(char) - base - desplazamiento) % 26 + base)
        else:
            resultado += char
    return resultado

print("=== Pruebas de César ===\n")
for d in range(26):
    descifrado = descifrar_cesar(texto_cifrado, d)
    print(f"Desplazamiento {d}:")
    print(descifrado[:200])  # mostramos solo los primeros 200 caracteres
    print("-" * 60)
