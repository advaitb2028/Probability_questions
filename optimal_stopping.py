import random
candidates = list(range(0, 100))

stopping_point = 37
trials = 10000
successes = 0

for i in range(0, trials):
    random.shuffle(candidates)
    best_candidate = max(candidates[0:stopping_point])
    chosen_candidate = candidates[-1]
    for i in range(stopping_point, len(candidates)):
        if candidates[i] > best_candidate:
            chosen_candidate = candidates[i]
            break
    if (chosen_candidate == max(candidates)):
        successes += 1

print(f"{100 * (successes / trials)}%")

        


