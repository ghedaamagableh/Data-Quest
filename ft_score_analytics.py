import sys

print("=== Player Score Analytics ===")

if len(sys.argv) < 2:
    print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
else:
    scores = []

    for value in sys.argv[1:]:
        try:
            number = int(value)
            scores.append(number)
        except:
            print("Invalid input detected:", value)
            exit()

    print("Scores processed:", scores)

    total_players = len(scores)
    total_score = sum(scores)
    average_score = total_score / total_players
    high_score = max(scores)
    low_score = min(scores)
    score_range = high_score - low_score

    print("Total players:", total_players)
    print("Total score:", total_score)
    print("Average score:", average_score)
    print("High score:", high_score)
    print("Low score:", low_score)
    print("Score range:", score_range)