if __name__ == "__main__":
    # Leer archivo original
    with open("classmate.txt", "r", encoding="utf-8") as f:
        contenido = f.read()

    # Quitar espacios y el carácter ´
    contenido_limpio = contenido.replace(" ", "").replace("´", "")

    # Guardar en nuevo archivo
    with open("ex2_def.txt", "w", encoding="utf-8") as f:
        f.write(contenido_limpio)

    print("✅ Texto limpiado guardado en ex2_def.txt")
