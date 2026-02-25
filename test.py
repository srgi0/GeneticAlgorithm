import numpy as np
from ga import Individual, CrossOver, Gene

individual_1 = Individual([Gene(0), Gene(1)])
individual_2 = Individual([Gene(2), Gene(3)])
individual_1.print()
individual_2.print()

child_1, child_2 = CrossOver.single_point((individual_1, individual_2))
child_1.print()
child_2.print()
