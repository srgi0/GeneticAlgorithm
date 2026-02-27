from GAElements import Gene, Individual, Population
import ParentsSelection, CrossOver, Mutation

class GA:
    def __init__(self, n_individuals: int, genes_model: list[Gene], n_generations: int, fitness_function: Callable, n_parents_matching: int):
        self.n_individuals = n_individuals
        self.genes_model = genes_model
        self.n_generations = n_generations
        self.actual_population = self.generate_initial_population()
        self.fitness_function = fitness_function
        self.n_parents_matching = n_parents_matching
    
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
        generation_number = 0
        while generation_number < self.n_generations:
            print(f'Generation {generation_number}') 
            # evaluate actual population
            self.actual_population.evaluate_population_individuals(self.fitness_function)
            # selecting parents
            parents_matching = ParentsSelection.my_roulette_wheel(self.actual_population, self.n_parents_matching)

            # organazing parents two in two
            new_population_individuals: list[Individual] = []
            for i in range(0, self.n_parents_matching, 2):
                parent_1 = parents_matching[i]
                parent_2 = parents_matching[i+1]
                # doing crossover
                child_1, child_2 = CrossOver.single_point((parent_1, parent_2))
                # doing mutation
                Mutation.random_resetting(child_1)
                Mutation.random_resetting(child_2)
                new_population_individuals.append(child_1)
                new_population_individuals.append(child_2)
            self.actual_population = Population(new_population_individuals)
            print('-------------------------------------------------------')
            self.print_actual_population()

            generation_number += 1
        # printing last generation population
        self.print_actual_population()
 
    def print_actual_population(self):
        self.actual_population.print()
            
             
#class Generation:
#    def __init__(self):
#        self.population = population
#
#    def generate_population(self):
                 
