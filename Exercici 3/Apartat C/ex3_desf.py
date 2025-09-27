import csv
import string
from collections import defaultdict

alphabet = string.ascii_lowercase

# Frecuencias del castellano normalizadas
spanish_freqs = {
    'a':12.53,'b':1.42,'c':4.68,'d':5.86,'e':13.68,
    'f':0.69,'g':1.01,'h':0.70,'i':6.25,'j':0.44,
    'k':0.02,'l':4.97,'m':3.15,'n':6.71,'ñ':0.31,
    'o':8.68,'p':2.51,'q':0.88,'r':6.87,'s':7.98,
    't':4.63,'u':3.93,'v':0.90,'w':0.01,'x':0.22,
    'y':0.90,'z':0.52
}
total = sum(spanish_freqs.values())
spanish_freqs = {k:v/total for k,v in spanish_freqs.items() if k in alphabet}

# Leer CSV de frecuencias
freqs_por_grupo = defaultdict(dict)
with open("frecuencias_grupos.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        grupo = int(row["Grupo"])
        letra = row["Letra"]
        cnt = int(row["Recuento"])
        freqs_por_grupo[grupo][letra] = cnt

# Calcular clave
clave = ""
clave = ""
for grupo in sorted(freqs_por_grupo.keys()):
    freqs = freqs_por_grupo[grupo]
    total = sum(freqs.values())
    f_rel = {l: freqs.get(l,0)/total for l in alphabet}

    best_shift, best_score = None, -1
    for k in range(26):
        score = 0
        for i, l in enumerate(alphabet):
            shifted = alphabet[(i-k)%26]
            score += f_rel[l] * spanish_freqs.get(shifted,0)
        if score > best_score:
            best_score = score
            best_shift = k

    clave += alphabet[best_shift]
    print(f"Grupo {grupo}: mejor desplazamiento {best_shift} → clave '{alphabet[best_shift]}'")

print("\nClave estimada:", clave)

