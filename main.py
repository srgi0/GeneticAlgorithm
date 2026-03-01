from GAElements import Gene
from ga import GA
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib import pyplot as plt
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

# ----------------------- EXTRA -------------------------------------------

    # plotting graph of x and y values along generations history
    gene_1_alleles = []
    gene_2_alleles = []
    generations_numbers = []
    # plotting graph of solutions score along generations
    solutions_score = []
    for g, generation in enumerate(genetic_algorithm.generations):
        gene_1_alleles.append(generation.solution.genes[0].allele)
        gene_2_alleles.append(generation.solution.genes[1].allele)
        generations_numbers.append(g)
        # plotting graph of solutions score along generations
        solutions_score.append(generation.solution.score)

    x = np.array(gene_1_alleles)
    y = np.array(gene_2_alleles)
    g = np.array(generations_numbers)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 4))
    ax1.plot(g, x, label='Gene 1 (x)', color='blue')
    ax1.plot(g, y, label='Gene 2 (y)', color='green')
    ax1.legend()
    ax1.grid()
    ax1.set_title('Genes allele graphs along generations')
    ax1.set_xlabel('Generations')
    ax1.set_ylabel('Allele')

    
    # plotting graph of solutions score along generations
    s = np.array(solutions_score)
    ax2.plot(g, s, label='Score', color='black')
    ax2.legend()
    ax2.grid()
    ax2.set_title('Score from solution of generations')
    ax2.set_xlabel('Generations')
    ax2.set_ylabel('Score')
    plt.show()
