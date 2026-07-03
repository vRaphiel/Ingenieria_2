import sys
from typing import Dict, Union, List

# Inicializar mappings globales
distances_true: Dict[int, int] = {}
distances_false: Dict[int, int] = {}


def update_maps(condition_num: int, d_true: int, d_false: int):
    global distances_true, distances_false

    if condition_num in distances_true.keys():
        distances_true[condition_num] = min(
            distances_true[condition_num], d_true)
    else:
        distances_true[condition_num] = d_true

    if condition_num in distances_false.keys():
        distances_false[condition_num] = min(
            distances_false[condition_num], d_false)
    else:
        distances_false[condition_num] = d_false


def clear_maps():
    global distances_true, distances_false
    distances_true.clear()
    distances_false.clear()


def get_true_distance(condition_num: int) -> Union[int, None]:
    global distances_true
    if condition_num in distances_true.keys():
        return distances_true[condition_num]
    else:
        return None


def get_false_distance(condition_num: int) -> Union[int, None]:
    global distances_false
    if condition_num in distances_false.keys():
        return distances_false[condition_num]
    else:
        return None


def has_reached_condition(condition_num: int) -> bool:
    global distances_true, distances_false
    return condition_num in distances_true.keys() or condition_num in distances_false.keys()


def evaluate_condition(condition_num: int, op: str, lhs: Union[str, int], rhs: Union[str, int, Dict, List]) -> bool:
    result = False
    distance = None

    #LHS es un char y RHS es un char o un diccionario (para In)
    if isinstance(lhs, str) and len(lhs) == 1:
        lhs_val = ord(lhs)
        if op == "In" and isinstance(rhs, dict):
            rhs_collection = {ord(k) for k in rhs.keys()}
            result = lhs_val in rhs_collection
            distance = 0 if result else min((abs(lhs_val - val) for val in rhs_collection), default=sys.maxsize)
            if result:
                update_maps(condition_num, 0, 1)
            else:
                update_maps(condition_num, distance, 0)
        elif isinstance(rhs, str) and len(rhs) == 1:
            rhs_val = ord(rhs)
            result = evaluateConditionOperationAux(condition_num,op, lhs_val, rhs_val)
        else:
            raise TypeError("Invalid types in no instance comparison")

    # LHS es un int y RHS es un int o una lista (para In)
    elif isinstance(lhs, int) and op == "In" and isinstance(rhs, list):
        result = lhs in rhs
        if result:
            update_maps(condition_num, 0, 1)
        else:
            if not rhs:
                update_maps(condition_num, sys.maxsize, 0) #rhs vacio
            else:
                update_maps(condition_num, min(abs(lhs - item) for item in rhs), 0)

    # LHS y RHS son ambos int
    elif isinstance(lhs, int) and isinstance(rhs, int):
        result = evaluateConditionOperationAux(condition_num, op, lhs, rhs)
    else:
        raise TypeError("Invalid types in no instance comparison")

    return result

#Es necesario por los casos especificos. Por ejemplo, < necesita sumar la cte k.
def evaluateConditionOperationAux(condition_num, op, lhs, rhs):
    if op == "Eq":
        result = lhs == rhs
        if result:
            update_maps(condition_num, 0, 1)
        else:
            update_maps(condition_num, abs(lhs - rhs), 0)
    elif op == "Ne":
        result = lhs != rhs
        if result:
            update_maps(condition_num, 0, abs(lhs - rhs))
        else:
            update_maps(condition_num, 1, 0)
    elif op == "Lt":
        result = lhs < rhs
        if result:
            update_maps(condition_num, 0, abs(lhs - rhs))
        else:
            update_maps(condition_num, abs(lhs - rhs) + 1, 0)
    elif op == "Gt":
        result = lhs > rhs
        if result:
            update_maps(condition_num, 0, abs(lhs - rhs))
        else:
            update_maps(condition_num, abs(lhs - rhs) + 1, 0)
    elif op == "Le":
        result = lhs <= rhs
        if result:
            update_maps(condition_num, 0, abs(lhs - rhs) + 1)
        else:
            update_maps(condition_num, abs(lhs - rhs), 0)
    elif op == "Ge":
        result = lhs >= rhs
        if result:
            update_maps(condition_num, 0, abs(lhs - rhs) + 1)
        else:
            update_maps(condition_num, abs(lhs - rhs), 0)
    else:
        raise ValueError("Invalid op: Invalid instruction in no instance comparison")

    return result