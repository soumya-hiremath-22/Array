# Program to process an array of scores

def process_scores(scores):
    # Validate scores
    for s in scores:
        if not isinstance(s, (int, float)) or not (0 <= s <= 100):
            raise ValueError(f"Invalid score: {s}")

    average = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)

    # Grade distribution
    grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

    for s in scores:
        if s >= 90:
            grades["A"] += 1
        elif s >= 80:
            grades["B"] += 1
        elif s >= 70:
            grades["C"] += 1
        elif s >= 60:
            grades["D"] += 1
        else:
            grades["F"] += 1

    # Output results
    print("Scores:", scores)
    print("Average Score:", average)
    print("Highest Score:", highest)
    print("Lowest Score:", lowest)
    print("Grade Distribution:", grades)


# Example usage:
scores_list = [88, 92, 74, 63, 99, 81, 56]
process_scores(scores_list)
