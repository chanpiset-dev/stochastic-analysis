"""Verify the exact arithmetic in the worked Chapters 27–28 market."""
from fractions import Fraction as F

account = (F(1), F(2))
initial = F(2) / account[0]
terminal = tuple(s / account[1] for s in (F(2), F(6)))
reference = (F(3, 4), F(1, 4))
low, high = terminal

def expectation(probabilities, values):
    return sum(q * v for q, v in zip(probabilities, values))

def matching_upper_weight(price):
    return (price - low) / (high - low)

assert terminal == (1, 3)
assert tuple(s - initial for s in terminal) == (-1, 1)
assert expectation(reference, terminal) == F(3, 2)
upper = matching_upper_weight(initial)
equivalent = (1 - upper, upper)
assert equivalent == (F(1, 2), F(1, 2))
assert expectation(equivalent, terminal) == initial
assert tuple(s - 1 for s in terminal) == (0, 2)
assert matching_upper_weight(1) == 0 and reference[1] > 0
portfolio = tuple(-F(1, 2) + s / 2 for s in terminal)
assert portfolio == (0, 1)
assert -F(1, 2) + initial / 2 == expectation(equivalent, portfolio) == F(1, 2)
print('Verified discounted state values, both gain vectors, strict positivity, and replication cost.')
