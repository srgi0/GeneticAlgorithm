from GAElements import Gene
from ga import GA
import numpy as np

if __name__ == "__main__":
    def fitness_function(genes: list[Gene]):
        return np.exp(-(-np.cos(genes[0].allele) * np.cos(genes[1].allele) * np.exp(-((genes[0].allele - np.pi)**2 + (genes[1].allele - np.pi)**2))))

    genetic_algorithm = GA(
        n_individuals=248,
        n_generations=10000,
        genes_model=[
            Gene(name='x', ranges=(-10, 10)),
            Gene(name='y', ranges=(-10, 10))
        ],
        fitness_function = fitness_function,
        n_parents_matching = 6
    )
    genetic_algorithm.run()
    genetic_algorithm.set_best_solution()
    print(f'Best Solution:')
    genetic_algorithm.best_solution.print()

    genetic_algorithm.plot_alleles_and_score_graphs()
