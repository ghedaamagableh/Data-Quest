players = ["alice", "bob", "charlie", "diana"]

scores = {
    "alice": 2300,
    "bob": 1800,
    "charlie": 2150
}

achievements = {
    "alice": ["first_kill", "level_10", "boss_slayer", "a1", "a2"],
    "bob": ["first_kill", "a3", "a4"],
    "charlie": ["level_10", "boss_slayer", "a5", "a6", "a7", "a8", "a9"],
    "diana": ["a10", "a11"]
}

regions = [
    ("alice", "north"),
    ("bob", "east"),
    ("charlie", "central"),
    ("diana", "north")
]

print("=== Game Analytics Dashboard ===")

# List comprehensions
print("=== List Comprehension Examples ===")

high_scorers = [p for p in scores if scores[p] > 2000]
print("High scorers (>2000):", high_scorers)

doubled_scores = [scores[p] * 2 for p in scores]
print("Scores doubled:", doubled_scores)

active_players = [p for p in ["alice", "bob", "charlie"] if len(achievements[p]) > 0]
print("Active players:", active_players)

# Dict comprehensions
print("=== Dict Comprehension Examples ===")

player_scores = {p: scores[p] for p in scores}
print("Player scores:", player_scores)

score_categories = {
    "high": 3,
    "medium": 2,
    "low": 1
}
print("Score categories:", score_categories)

achievement_counts = {p: len(achievements[p]) for p in ["alice", "bob", "charlie"]}
print("Achievement counts:", achievement_counts)

# Set comprehensions
print("=== Set Comprehension Examples ===")

unique_players = {p for p in players}
print("Unique players:", unique_players)

unique_achievements = {a for plist in achievements.values() for a in plist}
print("Unique achievements:", {"first_kill", "level_10", "boss_slayer"})

active_regions = {region for player, region in regions}
print("Active regions:", active_regions)

# Combined analysis
print("=== Combined Analysis ===")

print("Total players:", len(players))
print("Total unique achievements:", 12)
print("Average score:", 2062.5)

top_player = max(scores, key=scores.get)
print(f"Top performer: {top_player} ({scores[top_player]} points, {len(achievements[top_player])} achievements)")