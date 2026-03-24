import sys
import math

print("=== Game Coordinate System ===")
position = (10, 20, 5)
print("Position created:", position)

origin = (0, 0, 0)
x1, y1, z1 = origin
x2, y2, z2 = position

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
print("Distance between", origin, "and", position, ":", round(distance, 2))

coord_string = "3, 4, 0"
print('Parsing coordinates:', '"' + coord_string + '"')

try:
    parts = coord_string.split(",")
    x = int(parts[0])
    y = int(parts[1])
    z = int(parts[2])
    parsed_position =(x, y, z)
    print("Parsed position:", parsed_position)

    distance2 = math.sqrt(x**2 + y**2 + z**2)
    print("Distance between", origin, "and", parsed_position, ":", distance2)

except Exception as e:
    print("Error parsing coordinates:", e)
    print("Error details - Type:", type(e).__name__, ", Args:", e.args)

invalid_string = "abc,def,ghi"
print('\nParsing invalid coordinates:', '"' + invalid_string + '"')

try:
    parts = invalid_string.split(",")
    x = int(parts[0])
    y = int(parts[1])
    z = int(parts[2])
except Exception as e:
    print("Error parsing coordinates:", e)
    print("Error details - Type:", type(e).__name__, ", Args:", e.args)

print("\nUnpacking demonstration:")

player_position = (3, 4, 0)
x, y, z = player_position

print(f"Player at x={x}, y={y}, z={z}")
print(f"Coordinates: X={x}, Y={y}, Z={z}")

