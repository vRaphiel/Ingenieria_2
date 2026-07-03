import string
from typing import List, Set
from fuzzingbook.Coverage import Location
from fuzzingbook.MutationFuzzer import FunctionCoverageRunner
import random
from src.mutation_utils import delete_random_character, insert_random_character, change_random_character
from src.roulette_input_selector import RouletteInputSelector
from src.get_source_lines import get_source_lines

class MagicFuzzer:
    def __init__(self, initial_inputs, function_to_call, function_name_to_call = None) -> None:
        """Ejecuta inputs iniciales, almacenando la cobertura obtenida"""
        self.contributing_inputs = []
        self.covered_locations = set()
        self.input_to_path = {}
        self.initial_inputs = list(initial_inputs)
        self.function_name_to_call = function_name_to_call
        self.function_to_call = function_to_call
        self.runner = FunctionCoverageRunner(function_to_call)

        for an_input in initial_inputs:
            self.runner.run(an_input)
            current_coverage = self.runner.coverage()

            # Armamos un conjunto de todas las coberturas que se llamen igual a la funcion
            if function_name_to_call:
                filtered_coverage = {
                    cov for cov in current_coverage
                    if cov[0] == function_name_to_call
                }
            else:
                filtered_coverage = set(current_coverage)
            # Guardamos el path observado para este input
            self.input_to_path[an_input] = filtered_coverage

            # Vemos la diferencia de locations. De coberturas
            new_locations = filtered_coverage - self.covered_locations

            """ Si tenemos nuevas, actualizamos las locations y agregamos el input.
                - En primer iteracion funciona, agrega.
                - En segunda iteracion, solo funciona si hay diferencia. Si no, lo deja
            """
            if new_locations:
                self.contributing_inputs.append(an_input)
                self.covered_locations.update(new_locations)

    def get_contributing_inputs(self) -> List[str]:
        """Retorna la lista de los inputs que aumentaron la cobertura en el orden que fueron ejecutados"""
        return self.contributing_inputs

    def get_covered_locations(self) -> Set[Location]:
        """Retorna el conjunto de locaciones cubiertas de todas las ejecuciones"""
        return self.covered_locations

    def mutate(self, s: str) -> str:
        """Aplica al azar alguna de las tres operaciones de mutacion definidas en el archivo mutation_utils.py"""
        random_number = random.randint(0, 2)

        if random_number == 0:
            return insert_random_character(s)
        elif random_number == 1:
            return delete_random_character(s)
        else:
            return change_random_character(s)

    def fuzz(self):
        """
        Elije aleatoriamente un input s usando seleccion de ruleta sobre e(s),
        muta el input s utilizando la función mutate(s), y ejecuta el s mutado
        """
        if not self.contributing_inputs:
            base = random.choice(self.initial_inputs) if self.initial_inputs else ""
            s = self.mutate(base)
        else:
            selector = RouletteInputSelector(2)
            for s_existing in self.contributing_inputs:
                selector.add_new_execution(s_existing, self.input_to_path.get(s_existing, set()))
            s = selector.select()
            s = self.mutate(s)

        self.runner.run(s)
        current_coverage = self.runner.coverage()

        # Conjunto de coverage
        if self.function_name_to_call:
            filtered_coverage = {
                cov for cov in current_coverage
                if cov[0] == self.function_name_to_call
            }
        else:
            filtered_coverage = set(current_coverage)

        # Esto es valido porque son conjuntos
        new_locations = filtered_coverage - self.covered_locations
        self.input_to_path[s] = filtered_coverage

        """ Si tenemos nuevas, actualizamos las locations y agregamos el input.
            - En primer iteracion funciona, agrega.
            - En segunda iteracion, solo funciona si hay diferencia. Si no, lo deja
        """

        if new_locations:
            self.contributing_inputs.append(s)
            self.covered_locations.update(new_locations)

    def run_until_covered(self) -> int:
        """
        Corre una campania del MagicFuzzer hasta cubrir todas las lineas del programa.
        Retorna la cantidad de iteraciones realizadas.
        """
        total_lines = get_source_lines(self.function_to_call)
        target_count = max(0, total_lines - 1)

        iterations = 0
        max_iterations = 10000 # Cortamos si no encuentra en 10000 iteraciones.

        while len(self.covered_locations) < target_count and iterations < max_iterations:
            self.fuzz()
            iterations += 1
        return iterations

    def run_iterations(self, n: int) -> None:
        """
        Corre una campaña del MagicFuzzer por n iteraciones.
        """
        for _ in range(n):
            self.fuzz()