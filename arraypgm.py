# Program to process an array of scores

def process_scores(scores):
    # Validate scores
    for s in scores:
        if not isinstance(s, (int, float)) or not (0 <= s <= 100):
            raise ValueError(f"Invalid score: {s}")

    # ----- Manual maximum and minimum logic -----
    manual_max = scores[0]
    manual_min = scores[0]

    for s in scores:
        if s > manual_max:
            manual_max = s
        if s < manual_min:
            manual_min = s

    # Average score
    average = sum(scores) / len(scores)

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
    print("Highest Score (manual):", manual_max)
    print("Lowest Score (manual):", manual_min)

    # Optionally show built-in results too:
    print("Highest Score (built-in):", max(scores))
    print("Lowest Score (built-in):", min(scores))

    print("Grade Distribution:", grades)


# Example usage:
scores_list = [88, 92, 74, 63, 99, 81, 56]
process_scores(scores_list)
