from collections import defaultdict

lines = [
    "data analytics with python",
    "python and hadoop mapreduce",
    "data science and analytics"
]

def mapper(line):
    return [(word.lower(), 1) for word in line.split()]

def reducer(mapped_pairs):
    grouped = defaultdict(list)
    for key, val in mapped_pairs:
        grouped[key].append(val)
    return {key: sum(vals) for key, vals in grouped.items()}

mapped = [pair for line in lines for pair in mapper(line)]
result = reducer(mapped)

for word, count in sorted(result.items()):
    print(f"{word}: {count}")