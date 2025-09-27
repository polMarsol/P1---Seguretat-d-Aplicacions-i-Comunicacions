# Análisis de frecuencia de letras
def analisis_frecuencia(texto):
    from collections import Counter
    texto = texto.lower()
    letras = [c for c in texto if c.isalpha()]
    total = len(letras)
    frecuencias = Counter(letras)
    print("\nFrecuencia de letras:")
    for letra, freq in frecuencias.most_common():
        print(f"{letra}: {freq} ({freq/total:.2%})")

# Cifrado / Descifrado César
def cifrado_cesar(texto, desplazamiento):
    resultado = ''
    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            resultado += chr((ord(char) - base + desplazamiento) % 26 + base)
        else:
            resultado += char
    return resultado

def descifrado_cesar(texto, desplazamiento):
    return cifrado_cesar(texto, -desplazamiento)

# Fuerza bruta: probar todas las claves
def fuerza_bruta(texto):
    candidatos = []
    for k in range(26):
        cand = descifrado_cesar(texto, k)
        candidatos.append((k, cand))
    return candidatos

# Detección automática simple (busca palabras comunes en inglés)
def detectar_clave(texto):
    palabras = [" THE ", " AND ", " YOU ", " THAT ", " ALL "]
    mejores = []
    for k, cand in fuerza_bruta(texto):
        s = cand.upper()
        score = sum(s.count(p) for p in palabras)
        mejores.append((score, k, cand))
    mejores.sort(reverse=True)  # mayor score primero
    return mejores[0]  # (score, clave, texto_descifrado)

if __name__ == "__main__":
    texto = "T SLGP DPPY ESTYRD JZF APZAWP HZFWO YZE MPWTPGP, LEELNV DSTAD ZY QTCP ZQQ ESP DSZFWOPC ZQ ZCTZY, T HLENSPO N-MPLXD RWTEEPC TY ESP OLCV YPLC ESP ELYYSLFDPC RLEP. LWW ESZDP XZXPYED HTWW MP WZDE TY ETXP, WTVP EPLCD TY CLTY. ETXP EZ OTP."
    # 1) Fuerza bruta: imprimir todas las opciones
    for k, cand in fuerza_bruta(texto):
        print(f"Clave {k:2d}: {cand}")

    # 2) Detección automática: selecciona la mejor
    score, clave, descifrado = detectar_clave(texto)
    print("\n-- Detección automática --")
    print("Clave detectada:", clave)
    print("Texto descifrado:\n", descifrado)

    # 3) Análisis de frecuencia sobre el texto original
    analisis_frecuencia(texto)
