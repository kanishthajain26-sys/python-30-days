points = [
    (2, 3),
    (5, 1),
    (1, 1),
    (4, 4),
    (3, 2)
]

closest_point = points[0]
smallest_distance = float("inf")

for point in points:
    x, y = point

    distance = (x ** 2 + y ** 2) ** 0.5

    if distance < smallest_distance:
        smallest_distance = distance
        closest_point = point

print("Closest Point:", closest_point)
print("Distance from Origin:", smallest_distance)