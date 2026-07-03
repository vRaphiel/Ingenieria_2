from src.evaluate_condition import evaluate_condition


def crazy_arithmetic_instrumented(s: str) -> int:
    """Calculadora con problemas existenciales.
    Evalúa una expresión aritmética simple con números de múltiples dígitos y '+'.
    Pero hace un poco lo que le da la gana en cuando a aritmética.
    Devuelve el resultado como un entero. Lanza ValueError para entradas inválidas."""

    # Mapping of valid digit characters
    numbers = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
               '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}

    s += '+'  # Add a trailing '+' to handle the last number

    result = 0
    current_num = 0
    i = 0
    while evaluate_condition(1, 'Lt', i, len(s)): # c1
        c = s[i]
        if evaluate_condition(2, 'In', c, numbers): # c2
            current_num = current_num * 10 + numbers[c]
        elif evaluate_condition(3, 'Eq', c, '+'): # c3
            if evaluate_condition(4, 'Gt', current_num, 15): # c4
                if evaluate_condition(5, 'Le', current_num, 24): # c5
                    result += current_num * current_num
                elif evaluate_condition(6, 'Lt', current_num, 100): # c6
                    result *= current_num
                else:
                    result += current_num
            else:
                result += current_num
            current_num = 0
        else:
            raise ValueError("Invalid character in expression")
        i += 1

    return result
