#tuples exercise
scores = (7, 9, 9, 8, 9)
print("# of 7:",scores.count(7))
print("# of 9:",scores.count(9))
print("# of 2:",scores.count(2))

scores = (98, 96, 91, 88, 64)
winner, *rest = scores
print(winner)
print(rest)
