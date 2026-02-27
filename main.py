from GAElements import Gene
from ga import GA

if __name__ == "__main__":
    def fitness_function(genes: list[Gene]):
        return 1/(genes[0].allele**2.0 + genes[1].allele**2.0 + 1e-5)

    genetic_algorithm = GA(
        n_individuals=1000,
        n_generations=1000,
        genes_model=[
            Gene(name='x', ranges=(-5, 5)),
            Gene(name='y', ranges=(-5, 5))
        ],
        fitness_function = fitness_function,
        n_parents_matching = 6
    )
    genetic_algorithm.run()
