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
        self.relative_score = 0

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
