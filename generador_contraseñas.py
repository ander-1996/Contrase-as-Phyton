import random
import string

def generar_contraseña(longitud=12):
    # Caracteres que se usarán: letras, números y símbolos
    caracteres = string.ascii_letters + string.digits + string.punctuation
    contraseña = ''.join(random.choice(caracteres) for _ in range(longitud))
    return contraseña

def main():
    print("¡Bienvenido al Generador de Contraseñas!")
    longitud = input("Ingresa la longitud de la contraseña (por defecto 12): ")
    if longitud.isdigit():
        longitud = int(longitud)
    else:
        longitud = 12

    contraseña_segura = generar_contraseña(longitud)
    print(f"Tu contraseña segura es: {contraseña_segura}")

if __name__ == "__main__":
    main()