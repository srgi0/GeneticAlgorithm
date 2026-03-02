from GAElements import Gene
from ga import GA
import numpy as np

if __name__ == "__main__":
    def fitness_function(genes: list[Gene]):
        return np.e**(-(genes[0].allele**2.0 + genes[1].allele**2.0 + 1e-5))

    genetic_algorithm = GA(
        n_individuals=248,
        n_generations=1000,
        genes_model=[
            Gene(name='x', ranges=(-5, 5)),
            Gene(name='y', ranges=(-5, 5))
        ],
        fitness_function = fitness_function,
        n_parents_matching = 6
    )
    genetic_algorithm.run()
    genetic_algorithm.set_best_solution()
    print(f'Best Solution:')
    genetic_algorithm.best_solution.print()

    genetic_algorithm.plot_alleles_and_score_graphs()
