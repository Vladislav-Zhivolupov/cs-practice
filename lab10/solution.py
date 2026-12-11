import numpy as np


def make_table(rows, columns):
    numbers = np.arange(rows * columns)
    table = numbers.reshape(rows, columns)
    return table.tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.asarray(matrix, dtype=float)
    part = arr[row_start:row_stop, column_start:column_stop]
    return part.tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix, vector):
    a = np.asarray(matrix, dtype=float)
    v = np.asarray(vector, dtype=float)
    result = a @ v
    return result.tolist()


def matrix_multiply(left, right):
    a = np.asarray(left, dtype=float)
    b = np.asarray(right, dtype=float)
    result = a @ b
    return result.tolist()


def transpose_matrix(matrix):
    arr = np.asarray(matrix, dtype=float)
    return arr.T.tolist()


def solve_system(matrix, vector):
    a = np.asarray(matrix, dtype=float)
    b = np.asarray(vector, dtype=float)
    x = np.linalg.solve(a, b)
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor):
    arr = np.asarray(tensor, dtype=float)
    result = arr.mean(axis=-1)
    return result.tolist()


def point_distance(first, second):
    a = np.asarray(first, dtype=float)
    b = np.asarray(second, dtype=float)
    distance = np.linalg.norm(a - b)
    return round(float(distance), 6)
