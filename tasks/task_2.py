def cosinus_distance(a,b):
    if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)):
        print("Ошибка. Оба аргумента должны быть списками или кортежами")
        return

    if len(a) == 0 or len(b) == 0:
        print("Ошибка. Векторы не должны быть пустыми")
        return

    if len(a) != len(b):
        print("Ошибка. длины векторов не совпадают.")
        return

    try:
        a_vals = [float(x) for x in a]
        b_vals = [float(x) for x in b]
    except (TypeError, ValueError):
        print("Ошибка. Все элементы векторов должны быть числами.")
        return

    dot = 0.0
    sumsq_a = 0.0
    sumsq_b = 0.0

    for x, y in zip(a_vals, b_vals):
        dot += x * y
        sumsq_a += x * x
        sumsq_b += y * y

    if sumsq_a == 0.0 or sumsq_b == 0.0:
        print("Ошибка: косинусное расстояние не определено для нулевого вектора.")
        return

    norm_a = sumsq_a ** 0.5
    norm_b = sumsq_b ** 0.5
    cos_sim = dot / (norm_a * norm_b)

    cos_dist = 1.0 - cos_sim
    print(cos_dist)