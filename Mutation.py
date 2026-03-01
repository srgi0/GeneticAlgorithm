import random

from GAElements import Individual

def random_resetting(individual: Individual):
        """
        A random gene is picked and inserted into a different random position, shifting the other genes, suitable for permutation problems.
        """
        # Range: The function returns a value N such a\leq N\leq B  that.
        gene_idx = random.randint(0, individual.n_genes - 1)
        gene = individual.genes[gene_idx]
        rng = random.SystemRandom() 
        individual.genes[gene_idx].allele = rng.uniform(gene.ranges[0], gene.ranges[1])

