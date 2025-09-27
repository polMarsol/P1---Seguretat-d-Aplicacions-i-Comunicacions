from collections import Counter
import string
import csv

# Leer texto
with open("ex3_cifrado_clean.txt", "r", encoding="utf-8") as f:
    text = f.read().strip().lower()

alphabet = string.ascii_lowercase

# Dividir texto en grupos según longitud de clave
def dividir_por_clave(text, key_len=6):
    grupos = ["" for _ in range(key_len)]
    i_letra = 0
    for c in text:
        if c in alphabet:
            grupos[i_letra % key_len] += c
            i_letra += 1
    return grupos


grupos = dividir_por_clave(text, 6)

# Guardar resultados en CSV
with open("frecuencias_grupos.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    # Cabecera
    writer.writerow(["Grupo", "Letra", "Recuento", "Frecuencia"])
    
    for i, g in enumerate(grupos):
        total = len(g)
        freqs = Counter(g)
        for letra in alphabet:
            cnt = freqs[letra]
            freq_rel = cnt/total if total > 0 else 0
            writer.writerow([i, letra, cnt, f"{freq_rel*100:.2f}%"])

print("✅ Resultados guardados en 'frecuencias_grupos.csv'")
