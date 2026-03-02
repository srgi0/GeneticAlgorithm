# is it normal that my genetic algorithm is getting next to full score and after it it get a really bad escore

Visão geral criada por IA (Google)
Yes, it is very common for genetic algorithms (GAs) to show "high-score" behavior (rapid improvement to a near-optimal solution) followed by a sudden, sharp drop in performance. This phenomenon is known as premature convergence or a "loss of genetic diversity". 
Chris Woody Woodruff
Chris Woody Woodruff
 +2
While it feels like a failure, it is actually a standard behavior in GA development, often indicating a problem with your population diversity or mutation rate. 
Why This Happens (The Causes)
Premature Convergence & Loss of Diversity: Your initial population may have found a local optimum (a "good-enough" solution) very quickly. Because this solution is better than the rest of the generation, the selection process favors it. Eventually, all individuals in the population become genetically identical to this mediocre solution, and the algorithm loses the genetic material needed to explore further.
Lack of Mutation/Exploration: If your mutation rate is too low, the algorithm cannot "mutate" away from this local optimum. If it is too high, it turns into a random search, destroying good solutions.
Elitism Failing: If you use elitism (keeping the best individual), it might be keeping a "good-looking" but actually bad solution, while mutation isn't producing anything better.
Stochastic Nature: Genetic algorithms are stochastic (probabilistic). Sometimes a good gene combination is accidentally lost during crossover or mutation, causing a drop. 
Chris Woody Woodruff
Chris Woody Woodruff
 +4
How to Fix It (Solutions)
Increase Mutation Rate: This is the most effective way to escape a local optimum. If your rate is 1% (
), try 
 or 
.
Implement "Diversity Preservation": Instead of selecting only the top performers, use Tournament Selection or Roulette Wheel Selection to give less-fit individuals a chance to contribute to the next generation, maintaining variety in the gene pool.
Increase Population Size: A larger population is less likely to become uniform too quickly.
Use "Island Models" (Parallel GAs): Run several smaller GAs separately (on different islands) and occasionally swap individuals between them to keep the overall pool diverse.
Check Your Fitness Function: Make sure it is "discriminating." If too many solutions get similar, high scores, the GA cannot distinguish between them to pick the best path. 
Stack Overflow
Stack Overflow
 +4
What to Monitor
Average vs. Best Fitness: If the best fitness stays the same while the average fitness drops suddenly, your population has become too similar.
Mutation Effect: Mutation should cause small, productive changes. If it causes huge, erratic jumps, it is too high. 
In short, your GA is finding a local peak, dying on top of it, and not having the diversity to move to a higher peak. Increase your mutation rate and ensure your selection process allows for diversity. 
