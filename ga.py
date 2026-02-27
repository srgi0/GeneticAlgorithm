import random
import copy

class Gene:
    def __init__(self, allele: float = None, name: str = 'default', ranges: tuple = (0,1)):
        self.allele = random.uniform(ranges[0], ranges[1])
        if allele != None:
            self.allele = allele
        self.name=name
        self.ranges=ranges

    def print(self):
        print(f"Name: {self.name} | Allele: {self.allele} | Ranges: {self.ranges}")

class Individual:
    def __init__(self, genes: list[Gene]):
        self.genes = genes
        self.score = 0
        self.n_genes = len(genes)
        self.relative_score = 0

    def print(self):
        print(f"Genes:")
        for gene in self.genes:
            print(f"\t", end='')
            gene.print()
              
class Population:
    def __init__(self, individuals: list[Individual]):
        self.individuals = individuals
        self.solution = []
    
    def get_solution(self, n_solutions): 
        if n_solutions == 1:
            best_individual = self.individuals[0]
            for individual in self.individuals:
                if individual.score > best_individual.score:
                    best_individual = individual
            # as the best individual is just for viewing, it doesnt needs to be changed, and its better do not change it, because it will change the value in the self.individuals list.
            return best_individual

    def print(self):
        print('Individuals:')
        for idx,individual in enumerate(self.individuals):
            print(f'\tIndividual[{idx}]:')
            print(f'\t\t', end=''); individual.print()


class GA:
    def __init__(self, n_individuals: int, genes: list[Gene], n_generations: int):
        self.n_individuals = n_individuals
        self.genes = genes
        self.n_generations = n_generations
        self.actual_population = self.generate_initial_population()
    
    def generate_initial_population(self):
        population_individuals = []
        for i in range(self.n_individuals):
            population_individuals.append(Individual(self.genes)) 
        
        return Population(population_individuals)
    
    def print(self):
        self.actual_population.print()
            
             
#class Generation:
#    def __init__(self):
#        self.population = population
#
#    def generate_population(self):
         
        
class Mutation:
    def random_resetting(individual: Individual):
        """
        A random gene is picked and inserted into a different random position, shifting the other genes, suitable for permutation problems.
        """
        # Range: The function returns a value N such a\leq N\leq B  that.
        gene_idx = random.randint(0, individual.n_genes - 1)
        gene = individual.genes[gene_idx] 
        individual.genes[gene_idx] = random.uniform(gene.ranges[0], gene.ranges[1])
        

def create_random_initial_population (size, individualMapping):
    initialPopulation = [None]*size
    #for in range(size):
        #initialPopulation[i] = 
