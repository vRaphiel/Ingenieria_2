from typing import List

def magicFunction(k: float) -> int:
    array: List[float] = [5.0, 1.0, 3.0]
    c: int = 0
    for i in range(3):  # C1 (range(3) == [0, 1, 2])
        if array[i] + k == 0:  # C2
            c += 1
    return c