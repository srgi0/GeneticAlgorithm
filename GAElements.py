import numpy as np

class Gene:
    def __init__(self, allele: float = None, name: str = 'default', ranges: tuple = (0,1)):
        rng = np.random.default_rng()
        self.allele = rng.uniform(ranges[0], ranges[1])
        if allele != None:
            self.allele = allele
        self.name=name
        self.ranges=ranges

    def print(self):
        print('Printing gene details...')
        print(f"Name: {self.name} | Allele: {self.allele} | Ranges: {self.ranges}")

class Individual:
    def __init__(self, genes: list[Gene]):
        self.genes = genes
        self.score = 0
        self.n_genes = len(genes)
        self.relative_score = 0

    def print(self):
        print('Printing individual details...')
        print(f'Score: {self.score}')
        print(f"Genes:")
        for gene in self.genes:
            print(f"\t", end='')
            gene.print()

    def evaluate_score(self, fitness_function: Callable):
        self.score = fitness_function(self.genes)
              
class Population:
    def __init__(self, individuals: list[Individual]):
        self.individuals = individuals

    def evaluate_population_individuals(self, fitness_function: Callable):
        for individual in self.individuals:
            individual.evaluate_score(fitness_function)

    def print(self):
        print('Individuals:')
        for idx,individual in enumerate(self.individuals):
            print(f'\tIndividual[{idx}]:')
            print(f'\t\t', end=''); individual.print()


class Generation:
    def __init__(self, population: Population):
        self.population = population
        self.solution = None

    def get_solution(self, n_solutions: int = 1):
        if n_solutions == 1:
            best_individual = self.population.individuals[0]
            for individual in self.population.individuals:
                if individual.score > best_individual.score:
                    best_individual = individual
            # as the best individual is just for viewing, it doesnt needs to be changed, and its better do not change it, because it will change the value in the self.individuals list.
            self.solution = best_individual

    def print(self):
        print('Generation:')
        self.population.print()
        print('\tSOLUTION:')
        self.solution.print()
