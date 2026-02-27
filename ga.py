from GAElements import Gene, Individual, Population

class GA:
    def __init__(self, n_individuals: int, genes_model: list[Gene], n_generations: int, fitness_function: Callable):
        self.n_individuals = n_individuals
        self.genes_model = genes_model
        self.n_generations = n_generations
        self.actual_population = self.generate_initial_population()
        self.fitness_function = fitness_function
    
    def generate_initial_population(self):
        print('Generating initial population...')
        population_individuals = []
        for i in range(self.n_individuals):
            individual_genes = []
            for g in range(len(self.genes_model)):
                individual_genes.append(Gene(
                    name=self.genes_model[g].name,
                    ranges=(self.genes_model[g].ranges[0],self.genes_model[g].ranges[1])
                ))
            population_individuals.append(Individual(individual_genes)) 
        
        return Population(population_individuals)
   
    def run(self):
        print('Running GA...')
        # evaluate actual population
        self.actual_population.evaluate_population_individuals(self.fitness_function)
 
    def print_actual_population(self):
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
        
