from src.evaluate_condition import clear_maps, get_true_distance, get_false_distance
from src.individual import Individual


def get_fitness_for_target(individual: Individual, target_function) -> float:
    """ Calcula el fitness de un individuo para una función objetivo específica. """
    # Borro la información de branch coverage de ejecuciones anteriores
    # Recuerden que los diccionarios true_distances y false_distances son globales
    clear_maps()
    fitness = 0
    for item in individual.test_suite:
        try:
            target_function(item)
        except:
            continue

    if target_function.__name__ == "cgi_decode_instrumented":
        cantidadDeBranches = 5
    else:
        cantidadDeBranches = 6

    for i in range(1, cantidadDeBranches + 1):
        if get_true_distance(i) is not None:
            fitness += get_true_distance(i) / (get_true_distance(i) + 1)
        else:
            fitness += 1

        if get_false_distance(i) is not None:
            fitness += get_false_distance(i) / (get_false_distance(i) + 1) if get_false_distance(i) is not None else 1
        else:
            fitness += 1

    return fitness


def get_branch_coverage_percentage(individual: Individual, target_function) -> float:
    """ Función auxiliar para obtener el porcentaje de cobertura de ramas de un individuo """
    # Borro la información de branch coverage de ejecuciones anteriores
    # Recuerden que los diccionarios true_distances y false_distances son globales
    clear_maps()

    fitness = 0
    # TODO: COMPLETAR

    branchCubiertas = 0
    if target_function.__name__ == "cgi_decode_instrumented":
        totalDeBranch = 5
    else:
        totalDeBranch = 6

    get_fitness_for_target(individual, target_function)

    for i in range(1, totalDeBranch + 1):
        if get_true_distance(i) == 0:
            branchCubiertas += 1

        if get_false_distance(i) == 0:
            branchCubiertas += 1

    return (branchCubiertas / (totalDeBranch * 2)) * 100
