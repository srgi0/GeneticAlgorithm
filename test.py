from ga import Individual, CrossOver, Gene, Population
import ParentsSelection

individual_1 = Individual([Gene(0), Gene(1)])
individual_2 = Individual([Gene(2), Gene(3)])
individual_1.print()
individual_2.print()

child_1, child_2 = CrossOver.single_point((individual_1, individual_2))
child_1.print()
child_2.print()


individual_3 = Individual([Gene(5), Gene(7)])
individual_4 = Individual([Gene(7), Gene(9)])

population = Population([individual_1, individual_2, individual_3, individual_4])

individual_1.score = 0.1
individual_2.score = 0.4
individual_3.score = 0.7
individual_4.score = 0.9

print(population.individuals[0].score)

print(ParentsSelection.my_roulette_wheel(population, 4))
