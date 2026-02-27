from GAElements import Gene
from ga import GA

if __name__ == "__main__":
    def fitness_function(genes: list[Gene]):
        return genes[0].allele**2.0 + genes[1].allele**2.0

    genetic_algorithm = GA(
        n_individuals=10,
        n_generations=100,
        genes_model=[
            Gene(name='x', ranges=(-5, 5)),
            Gene(name='y', ranges=(-5, 5))
        ],
        fitness_function = fitness_function
    )
    genetic_algorithm.run()
    genetic_algorithm.print_actual_population()
