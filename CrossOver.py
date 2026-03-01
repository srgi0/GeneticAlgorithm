import random
from copy import deepcopy
from GAElements import Individual

def single_point(parents: tuple[Individual, Individual]) -> tuple[Individual, Individual]:
    n_genes = parents[0].n_genes
    point = random.randint(1, n_genes - 1)
    #print('CrossOver point', point)

    child_1 = Individual(deepcopy(parents[0].genes[0:point]) + deepcopy(parents[1].genes[point:n_genes]))
    child_2 = Individual(deepcopy(parents[1].genes[0:point]) + deepcopy(parents[0].genes[point:n_genes]))

    return (child_1, child_2)

