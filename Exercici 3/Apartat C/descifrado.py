import string

# Alfabeto
alphabet = string.ascii_lowercase
n = len(alphabet)
abc_index = {c: i for i, c in enumerate(alphabet)}

# Función Vigenère (descifrado)
def vigenere_decrypt(ciphertext, key):
    plaintext = []
    key_indices = [abc_index[c] for c in key]
    ki = 0
    for c in ciphertext.lower():
        if c in alphabet:
            shift = key_indices[ki % len(key)]
            pi = (abc_index[c] - shift) % n
            plaintext.append(alphabet[pi])
            ki += 1
        else:
            plaintext.append(c)  # mantiene espacios, saltos y signos
    return "".join(plaintext)

# Leer el texto cifrado CON ESPACIOS
with open("ex3_cifrado.txt", "r", encoding="utf-8") as f:
    cipher_text = f.read()

# Clave correcta
key = "patito"

# Descifrar
plain_text = vigenere_decrypt(cipher_text, key)

# Guardar el resultado
with open("ex3_descifrado.txt", "w", encoding="utf-8") as f:
    f.write(plain_text)

print("✅ Texto descifrado guardado en 'ex3_descifrado.txt'")
