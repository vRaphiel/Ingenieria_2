from string import printable
import random

def insert_random_character(s: str) -> str:
    """Retorna s con un caracter random insertado en una posicion al azar"""
    if len(s) == 0:
        return random.choice(printable)
    else:
        character = random.choice(printable)
        position = random.randint(0, len(s))
        return s[:position] + character + s[position:]


def delete_random_character(s: str) -> str:
    """Retorna s con un caracter random eliminado.
    Si la cadena esta vacia, no la modifica"""
    if len(s) > 0:
        position = random.randint(0, len(s))
        return s[:position] + s[position + 1:]
    return s

def change_random_character(s: str) -> str:
    """Retorna s con un caracter modificado en una posicion al azar.
    El caracter a modificar es reemplazado por otro caracter random.
    Si la cadena esta vacia, no la modifica."""
    if len(s) > 0:
        character = random.choice(printable)
        position = random.randint(0, len(s))
        return s[:position] + character + s[position + 1:]
    return s