import numpy as np

def _adjust_negative_scores(population: Population):
    # getting min score
    population_min_score = 0
    for individual in population.individuals:
        if individual.score < population_min_score:
            population_min_score = individual.score

    if population_min_score < 0:
        for individual in population.individuals:
            individual.score = individual.score - population_min_score

def my_roulette_wheel(population: Population, n_parents_matching: int):
    # The roullete pointer is spuned to get the first parent and again to get the second parent. 

    # procesing negative scores
    _adjust_negative_scores(population)

    # calculating population total score
    population_total_score = 0
    for individual in population.individuals:
        population_total_score += individual.score
 
    # calculating relative score for each individual of population
    for individual in population.individuals:
        individual.relative_score = individual.score/population_total_score
    # calculating probabilities
    relative_scores = [individual.relative_score for individual in population.individuals]
    # spunning the roullete pointer
    population_parents_match = np.random.choice(
        population.individuals,
        size=n_parents_matching,
        p=relative_scores,
        replace=True
    ).tolist()

    return population_parents_match
