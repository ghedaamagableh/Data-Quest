def game_events(n):
    players = ["alice", "bob", "charlie"]
    actions = ["killed monster", "found treasure", "leveled up"]

    for i in range(n):
        player = players[i % len(players)]
        level = (i % 15) + 1
        action = actions[i % len(actions)]

        yield player, level, action


def process_stream(n):
    total = 0
    high_level = 0
    treasure = 0
    level_up = 0

    for player, level, action in game_events(n):
        total += 1

        if level >= 10:
            high_level += 1

        if action == "found treasure":
            treasure += 1

        if action == "leveled up":
            level_up += 1

        if total <= 3:
            print(f"Event {total}: Player {player} (level {level}) {action}")

    print("...")

    print("=== Stream Analytics ===")
    print(f"Total events processed: {total}")
    print(f"High-level players (10+): {high_level}")
    print(f"Treasure events: {treasure}")
    print(f"Level-up events: {level_up}")
    print("Memory usage: Constant (streaming)")


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def primes(n):
    count = 0
    num = 2

    while count < n:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            yield num
            count += 1

        num += 1


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    n = 1000
    print(f"Processing {n} game events...")

    process_stream(n)

    print("=== Generator Demonstration ===")

    print("Fibonacci sequence (first 10): ", end="")
    first = True
    for num in fibonacci(10):
        if not first:
            print(", ", end="")
        print(num, end="")
        first = False

    print()

    print("Prime numbers (first 5): ", end="")
    first = True
    for num in primes(5):
        if not first:
            print(", ", end="")
        print(num, end="")
        first = False

    print()