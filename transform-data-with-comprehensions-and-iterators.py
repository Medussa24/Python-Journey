raw_scores = [" 8 ", "bad", "15", "", "8"]

# TODO 1: Clean, filter, and convert scores into integers.
clean_scores = [
    int(text.strip())
    for text in raw_scores
    if text.strip().isdigit()
]

# TODO 2: Map each score to ten times its value.
scaled_by_score = {
    score: score * 10
    for score in clean_scores
}

# TODO 3: Create a set containing distinct scores.
distinct_scores = {score for score in clean_scores}

# Display the collections.
print(clean_scores)
print(scaled_by_score)
print(sorted(distinct_scores))

# TODO 4: Create an iterator and retrieve its first value.
score_iterator = iter(clean_scores)

print(next(score_iterator))

# The remaining list has fewer values because next()
# already consumed the first item from the iterator.
print(list(score_iterator))
