import numpy as np
import numpy.typing as npt

import random

class Gene:
    def __init__(self, allele: float, name: str = 'default', ranges: tuple = (0,1)):
        self.allele = allele
        self.name=name
        self.ranges=ranges

    def print(self):
        print(f"Allele: {self.allele} | Name: {self.name} | Ranges: {self.ranges}")

class Individual:
    def __init__(self, genes: list[Gene]):
        self.genes = genes
        self.score = 0
        self.n_genes = len(genes)

    def print(self):
        print(f"Genes:")
        for gene in self.genes:
            print(f"\t", end='')
            gene.print()
              

class Population:
    def __init__(self, individuals: list[Individual]):
        self.individuals = individuals

class Generation:
    def __init__(self, population: Population):
        self.population = population
        

class CrossOver:
    def single_point(parents: tuple[Individual, Individual]) -> tuple[Individual, Individual]:
        n_genes = parents[0].n_genes
        print(n_genes)
        point = random.randint(1, n_genes - 1)
        print(point)

        child_1 = Individual(parents[0].genes[0:point] + parents[1].genes[point:n_genes])
        child_2 = Individual(parents[1].genes[0:point] + parents[0].genes[point:n_genes])

        return (child_1, child_2)

def create_random_initial_population (size, individualMapping):
    initialPopulation = [None]*size
    #for in range(size):
        #initialPopulation[i] = 
