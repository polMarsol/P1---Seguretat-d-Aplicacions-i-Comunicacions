from collections import defaultdict, Counter
import math

# --- Configuración ---
input_file = "ex3_cifrado_clean.txt"
min_len = 2
max_len = 8

# --- Leer fichero ---
with open(input_file, "r", encoding="utf-8") as f:
    text = f.read().strip()

# --- Función: Kasiski Examination ---
def kasiski(text, n=3):
    seq_positions = defaultdict(list)
    for i in range(len(text) - n + 1):
        seq = text[i:i+n]
        seq_positions[seq].append(i)

    distances = []
    for seq, positions in seq_positions.items():
        if len(positions) > 1:
            for i in range(len(positions)-1):
                distances.append(positions[i+1] - positions[i])

    # Calcular factores comunes
    factor_counts = Counter()
    for d in distances:
        for f in range(2, 21):  # posibles longitudes de clave
            if d % f == 0:
                factor_counts[f] += 1
    return factor_counts.most_common()

# --- Función: Índice de coincidencia ---
def indice_coincidencia(text):
    N = len(text)
    freqs = Counter(text)
    ic = sum(f*(f-1) for f in freqs.values()) / (N*(N-1))
    return ic

# --- Calcular IC por cada posible longitud de clave ---
def ic_por_longitud(text, max_len=20):
    resultados = {}
    for key_len in range(1, max_len+1):
        ics = []
        for i in range(key_len):
            subtexto = text[i::key_len]
            ics.append(indice_coincidencia(subtexto))
        resultados[key_len] = sum(ics)/len(ics)
    return resultados

# --- Ejecutar ---
print("[+] Resultados Kasiski (factores más probables):")
for factor, count in kasiski(text):
    print(f"Longitud candidata {factor} con {count} repeticiones")

print("\n[+] Resultados IC por longitud:")
ics = ic_por_longitud(text)
for k, v in ics.items():
    print(f"Longitud {k}: IC medio = {v:.4f}")
