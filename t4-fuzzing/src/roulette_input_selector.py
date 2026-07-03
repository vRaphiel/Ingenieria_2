from typing import Set
import random
from fuzzingbook.Coverage import Location
from fuzzingbook.GreyboxFuzzer import getPathID


class RouletteInputSelector:

    def __init__(self, exponent: int):
        """Guarda el exponente"""
        self.exponent: int = exponent
        self.path_frequency = {}
        self.pathid_for_input = {}

    def add_new_execution(self, s: str, s_path: Set[Location]):
        """Agrega una nueva ejecución del input s y su path"""
        path_id = getPathID(s_path)
        if s not in self.pathid_for_input:
            self.pathid_for_input[s] = path_id
        self.path_frequency[path_id] = self.path_frequency.get(path_id, 0) + 1

    def get_frequency(self, s: str) -> int:
        """Retorna la cantidad de apariciones del path_id de s. Retorna 0 si el input no fue ejecutado"""
        path_id = self.pathid_for_input.get(s)
        if path_id is None:
            return 0
        else:
            return self.path_frequency.get(path_id, 0)

    def get_energy(self, s: str) -> float:
        """Retorna el valor actual de e(s). Levanta una excepción si el input no fue ejecutado"""
        frequency = self.get_frequency(s)

        if frequency == 0:
            raise ValueError(f"Input frequency is 0")

        # La fórmula es E(s) = 1 / (frequency**exponent)
        return 1 / (frequency ** self.exponent)

    def select(self) -> str:
        """Elije aleatoriamente un s usando seleccion de ruleta sobre e(s)"""
        
        if not self.pathid_for_input:
            raise ValueError("There is no inputs registered for selection.")

        # Tengo fe en mis candidatos
        candidates = list(self.pathid_for_input.keys())
        energies = []
        total_energy = 0.0

        # Como piden ruleta, hay que normalizar los datos para tener probabilidades: Cada una entre 0 y 1 y que la suma de todos sea 1.
        for s in candidates:
            e_s = self.get_energy(s)
            energies.append(e_s)
            total_energy += e_s

        if total_energy <= 0.0:
            return random.choice(candidates)

        # Ruleta
        pick = random.uniform(0.0, total_energy)
        cumulative = 0.0
        for s, e_s in zip(candidates, energies):
            cumulative += e_s
            if pick <= cumulative:
                return s

        return candidates[-1]