# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(scores):
    if len(scores)<3:
        return 0
    max_scores=max(scores)
    min_scores=min(scores)
    total=sum(scores)-min_scores-max_scores
    average=total/(len(scores)-2)
    return average
