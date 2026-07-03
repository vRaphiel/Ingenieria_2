from random import choice, randint
import random


from src.create_population import create_test_case, get_random_character
from src.individual import Individual


def add_character(test_case: str) -> str:
    """
    Añade un caracter al azar a un test case.
    """
    # TODO: COMPLETAR
    if len(test_case) < 10:
        test_case = test_case + get_random_character()

    return test_case


def remove_character(test_case: str) -> str:
    """
    Elimina un caracter al azar de un test case.
    """
    # TODO: COMPLETAR
    if len(test_case) > 1:
        char_to_remove = choice(test_case)
        test_case = test_case.replace(char_to_remove, "", 1)

    return test_case


def modify_character(test_case: str) -> str:
    """
    Modifica un caracter al azar de un test case.
    """
    # TODO: COMPLETAR
    if len(test_case) > 1:
        characterToRemove = choice(test_case)
        test_case =  test_case.replace(characterToRemove, get_random_character(), 1)
    return test_case


def add_test_case(individual: Individual) -> Individual:
    """
    Añade un test case al azar a un individuo.
    """
    # TODO: COMPLETAR
    if len(individual.test_suite) < 15:
        individual.test_suite.append(create_test_case())
        
    return individual


def remove_test_case(individual: Individual) -> Individual:
    """
    Elimina un test case al azar de un individuo.
    """
    # TODO: COMPLETAR
    if len(individual.test_suite) > 1:
        individual.test_suite.remove(choice(individual.test_suite))

    return individual


def modify_test_case(individual: Individual) -> Individual:
    """
    Modifica un test case al azar de un individuo.
    """
    # TODO: COMPLETAR

    numeroDeModificacionTest = randint(1, 3)
    testToModify = choice(individual.test_suite)
    individual.test_suite.remove(testToModify)

    if numeroDeModificacionTest == 1:
        testToModify = add_character(testToModify)

    if numeroDeModificacionTest == 2:
        testToModify = modify_character(testToModify)

    if numeroDeModificacionTest == 3:
        testToModify = remove_character(testToModify)

    individual.test_suite.append(testToModify)

    return individual


def mutate(individual: Individual) -> Individual:
    """
    Aplica una mutación al azar a un individuo.
    """
    # TODO: COMPLETAR
    if len(individual.test_suite) >= 1:
        numeroDeMutacion = randint(1,3)

        if numeroDeMutacion == 1:
            add_test_case(individual)

        if numeroDeMutacion == 2:
            remove_test_case(individual)

        if numeroDeMutacion == 3:
            modify_test_case(individual)

    return individual


def mutation(mutation_function, mutation_prob, individual: Individual) -> Individual:
    """
    Muta a un individuo con una probabilidad dada.
    """
    # TODO: COMPLETAR
    randomMutationProb= random.random()

    if randomMutationProb <= mutation_prob:
        individual = mutation_function(individual)

    return individual
