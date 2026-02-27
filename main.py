from ga import GA, Gene

if __name__ == "__main__":
    genetic_algorithm = GA(
        n_individuals=10,
        n_generations=100,
        genes_model=[
            Gene(name='x', ranges=(-5, 5)),
            Gene(name='y', ranges=(-5, 5))
        ]
    )
    genetic_algorithm.print()
