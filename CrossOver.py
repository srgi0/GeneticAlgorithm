import random

from GAElements import Individual

def single_point(parents: tuple[Individual, Individual]) -> tuple[Individual, Individual]:
    n_genes = parents[0].n_genes
    point = random.randint(1, n_genes - 1)
    #print('CrossOver point', point)

    child_1 = Individual(parents[0].genes[0:point] + parents[1].genes[point:n_genes])
    child_2 = Individual(parents[1].genes[0:point] + parents[0].genes[point:n_genes])

    return (child_1, child_2)

