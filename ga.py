from GAElements import Gene, Individual, Population, Generation
import ParentsSelection, CrossOver, Mutation
import numpy as np

class GA:
    def __init__(self, n_individuals: int, genes_model: list[Gene], n_generations: int, fitness_function: Callable, n_parents_matching: int):
        self.n_individuals = n_individuals
        self.genes_model = genes_model
        self.n_generations = n_generations
        self.fitness_function = fitness_function
        self.n_parents_matching = n_parents_matching
        self.generations = []
        self.actual_generation = None
        self.best_solution = None
    
    def generate_initial_generation(self):
        print('Generating initial generation...')
        rng = np.random.default_rng()
        population_individuals = []
        for i in range(self.n_individuals):
            individual_genes = []
            for g in range(len(self.genes_model)):
                individual_genes.append(Gene(
                    name=self.genes_model[g].name,
                    ranges=(self.genes_model[g].ranges[0], self.genes_model[g].ranges[1]),
                    allele=rng.uniform(self.genes_model[g].ranges[0], self.genes_model[g].ranges[1])
                    )
                )
            population_individuals.append(Individual(individual_genes)) 
       
        self.generations.append(Generation(Population(population_individuals)))
        self.actual_generation = self.generations[0]
        self.actual_generation.population.evaluate_population_individuals(self.fitness_function)
        self.actual_generation.get_solution(n_solutions=1)
 
    def run(self):
        print('Running GA...')
        self.generate_initial_generation()
        print(f'Initial Generation') 
        self.actual_generation.print()
        generation_number = 1
        while generation_number < self.n_generations:
            print(f'Generation {generation_number}') 
            
            # selecting parents
            parents_matching = ParentsSelection.my_roulette_wheel(self.actual_generation.population, self.n_parents_matching)
            # organazing parents two in two
            new_population_individuals: list[Individual] = []
            # doing reproduction 2 in 2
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
            self.actual_generation = Generation(Population(new_population_individuals))
            # evaluate actual population
            self.actual_generation.population.evaluate_population_individuals(self.fitness_function)
            self.actual_generation.get_solution(n_solutions=1)
            print('-------------------------------------------------------')
            self.actual_generation.print()
            print('-------------------------------------------------------')

            self.generations.append(self.actual_generation)
            generation_number += 1

    def set_best_solution(self):
        print('Getting best solution...')
        best_score = float('-inf')
        best_score_idx = -1 
        for score_idx, generation in enumerate(self.generations):
            if generation.solution.score > best_score: 
                best_score = generation.solution.score
                best_score_idx = score_idx
        self.best_solution = self.generations[best_score_idx].solution
        
