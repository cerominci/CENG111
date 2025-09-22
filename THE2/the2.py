c = eval(input())

# Unpack points to separate lists for easier indexing
xs = [c[0][0], c[0][1], c[1][0], c[1][1], c[2][0], c[2][1], c[3][0], c[3][1]]  # original variable order

x0, y0, x1, y1, x2, y2, x3, y3 = xs
x = [x0, x1, x2, x3]
y = [y0, y1, y2, y3]

# Common extrema
x_min, x_max = min(x), max(x)
y_min, y_max = min(y), max(y)

# Shoelace area of the quadrilateral
poly_area = abs(
    (x0 * y1 + x1 * y2 + x2 * y3 + x3 * y0)
    - (y0 * x1 + y1 * x2 + y2 * x3 + y3 * x0)
) / 2

# Helper to compute trapezoid area between two consecutive vertices
def trap(i, j):
    return abs((y[i] + y[j])) * abs(x[j] - x[i]) / 2

area = 0.0

# 1) Peaks above x-axis, base below (variants) – subtract polygon area
if (x_min == x0 and x_max == x1) and (y_max == y0 > 0 or y_max == y1 > 0):
    area = trap(0, 1) - poly_area

elif (x_min == x1 and x_max == x2) and (y_max == y1 > 0 or y_max == y2 > 0):
    area = trap(1, 2) - poly_area

elif (x_min == x2 and x_max == x3) and (y_max == y2 > 0 or y_max == y3 > 0):
    area = trap(2, 3) - poly_area

elif (x_min == x3 and x_max == x0) and (y_max == y3 > 0 or y_max == y0 > 0):
    area = trap(3, 0) - poly_area

# 2) Peaks at/below x-axis – just trapezoid
elif (x_min == x0 and x_max == x1) and (y_max == y0 <= 0 or y_max == y1 <= 0):
    area = trap(0, 1)

elif (x_min == x1 and x_max == x2) and (y_max == y1 <= 0 or y_max == y2 <= 0):
    area = trap(1, 2)

elif (x_min == x2 and x_max == x3) and (y_max == y2 <= 0 or y_max == y3 <= 0):
    area = trap(2, 3)

elif (x_min == x3 and x_max == x0) and (y_max == y3 <= 0 or y_max == y0 <= 0):
    area = trap(3, 0)

# 3) Peaks above, feet above (variants) – just trapezoid
elif (x_min == x0 and x_max == x3) and (y_min == y0 >= 0 or y_min == y3 >= 0):
    area = trap(0, 3)

elif (x_min == x1 and x_max == x0) and (y_min == y1 >= 0 or y_min == y0 >= 0):
    area = trap(1, 0)

elif (x_min == x2 and x_max == x1) and (y_min == y2 >= 0 or y_min == y1 >= 0):
    area = trap(2, 1)

elif (x_min == x3 and x_max == x2) and (y_min == y3 >= 0 or y_min == y2 >= 0):
    area = trap(3, 2)

# 4) Peaks below, feet above – subtract polygon area
elif (x_min == x0 and x_max == x3) and (y_min == y0 < 0 or y_min == y3 < 0):
    area = trap(0, 3) - poly_area

elif (x_min == x1 and x_max == x0) and (y_min == y1 < 0 or y_min == y0 < 0):
    area = trap(1, 0) - poly_area

elif (x_min == x2 and x_max == x1) and (y_min == y2 < 0 or y_min == y1 < 0):
    area = trap(2, 1) - poly_area

elif (x_min == x3 and x_max == x2) and (y_min == y3 < 0 or y_min == y2 < 0):
    area = trap(3, 2) - poly_area

# 5) Middle-lowest vertex cases (>= 0)
elif (x_min == x0 and x_max == x2) and (y_min != y0 >= 0 or y_min != y2 >= 0):
    area = abs(x2 * y2 + x2 * y3 + x3 * y0 - (y0 * x0 + y2 * x3 + y3 * x0)) / 2

elif (x_min == x1 and x_max == x3) and (y_min != y1 >= 0 or y_min != y3 >= 0):
    area = abs(x3 * y3 + x3 * y0 + x0 * y1 - (y1 * x1 + y3 * x0 + y0 * x1)) / 2

elif (x_min == x2 and x_max == x0) and (y_min != y2 >= 0 or y_min != y0 >= 0):
    area = abs(x0 * y0 + x0 * y1 + x1 * y2 - (y2 * x2 + y0 * x1 + y1 * x2)) / 2

elif (x_min == x3 and x_max == x1) and (y_min != y3 >= 0 or y_min != y1 >= 0):
    area = abs(x1 * y1 + x1 * y2 + x2 * y3 - (y3 * x3 + y1 * x2 + y2 * x3)) / 2

# 6) Middle-lowest vertex cases (<= 0)
elif (x_min == x0 and x_max == x2) and (y_min != y0 <= 0 or y_min != y2 <= 0):
    area = abs(x2 * y2 + x2 * y1 + x1 * y0 - (y0 * x0 + y2 * x1 + y1 * x0)) / 2

elif (x_min == x1 and x_max == x3) and (y_min != y1 <= 0 or y_min != y3 <= 0):
    area = abs(x3 * y3 + x3 * y2 + x2 * y1 - (y1 * x1 + y3 * x2 + y2 * x1)) / 2

elif (x_min == x2 and x_max == x0) and (y_min != y2 <= 0 or y_min != y0 <= 0):
    area = abs(x0 * y0 + x0 * y3 + x3 * y2 - (y2 * x2 + y0 * x3 + y3 * x2)) / 2

elif (x_min == x3 and x_max == x1) and (y_min != y3 <= 0 or y_min != y1 <= 0):
    area = abs(x1 * y1 + x1 * y0 + x0 * y3 - (y3 * x3 + y1 * x0 + y0 * x3)) / 2

# 7) Middle-highest vertex cases (>= 0)
elif (x_min == x0 and x_max == x2) and (y_max != y0 >= 0 and y_max != y2 >= 0):
    area = abs(x2 * y2 + x2 * y3 + x3 * y0 - (y0 * x0 + y2 * x3 + y3 * x0)) / 2

elif (x_min == x1 and x_max == x3) and (y_max != y1 >= 0 and y_max != y3 >= 0):
    area = abs(x3 * y3 + x3 * y0 + x0 * y1 - (y1 * x1 + y3 * x0 + y0 * x1)) / 2

elif (x_min == x2 and x_max == x0) and (y_max != y2 >= 0 and y_max != y0 >= 0):
    area = abs(x0 * y0 + x0 * y1 + x1 * y2 - (y2 * x2 + y0 * x1 + y1 * x2)) / 2

elif (x_min == x3 and x_max == x1) and (y_max != y3 >= 0 and y_max != y1 >= 0):
    area = abs(x1 * y1 + x1 * y2 + x2 * y3 - (y3 * x3 + y1 * x2 + y2 * x3)) / 2

# 8) Middle-highest vertex cases (< 0)
elif (x_min == x0 and x_max == x2) and (y_min != y0 < 0 and y_min != y2 < 0):
    area = abs(x2 * y2 + x2 * y1 + x1 * y0 - (y0 * x0 + y2 * x1 + y1 * x0)) / 2

elif (x_min == x1 and x_max == x3) and (y_min != y1 < 0 and y_min != y3 < 0):
    area = abs(x3 * y3 + x3 * y2 + x2 * y1 - (y1 * x1 + y3 * x2 + y2 * x1)) / 2

elif (x_min == x2 and x_max == x0) and (y_min != y2 < 0 and y_min != y0 < 0):
    area = abs(x0 * y0 + x0 * y3 + x3 * y2 - (y2 * x2 + y0 * x3 + y3 * x2)) / 2

elif (x_min == x3 and x_max == x1) and (y_min != y3 < 0 and y_min != y1 < 0):
    area = abs(x1 * y1 + x1 * y0 + x0 * y3 - (y3 * x3 + y1 * x0 + y0 * x3)) / 2

print(f"{area:.2f}")
