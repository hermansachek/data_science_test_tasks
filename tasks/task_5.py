def query_word_distribution(queries: list[str]) -> dict[int, float]:

    total = len(queries)
    counts = {}

    for q in queries:
        word_count = len(q.split())
        counts[word_count] = counts.get(word_count, 0) + 1

    percentages = {k: round(v / total * 100, 2) for k, v in counts.items()}

    return percentages

#test of the written code on the example
search_queries = [
    "watch new movies",
    "coffee near me",
    "data science jobs in USA",
    "courses online"
]

result = query_word_distribution(search_queries)

for words, percent in sorted(result.items()):
    print(f"{words} words: {percent}%")