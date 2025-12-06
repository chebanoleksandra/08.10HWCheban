import numpy as np
import matplotlib.pyplot as plt

# # 21
# arr = np.random.randint(10, 101, 15)
# print("Масив:", arr)
# print("Мін:", arr.min())
# print("Макс:", arr.max())
# print("Середнє:", np.round(arr.mean(), 1))

# # 22
# arr = np.array([1, 2, 2, 3, 4, 4, 5])
# unique_arr = np.unique(arr)
# print("Унікальні:", unique_arr)
# print("Кількість:", unique_arr.size)

# # 23
# arr = np.arange(10, 31)
# arr[arr > 20] = 0
# print(arr)

# # 24
# arr = np.random.randint(-10, 11, 10)
# neg_count = np.sum(arr < 0)
# print("Масив:", arr)
# print("Від’ємних:", neg_count)

# # 25
# matrx = np.arange(1, 10).reshape(3, 3)
# print("Середнє по рядках:", matrx.mean(axis=1))
# print("Середнє по стовпцях:", matrx.mean(axis=0))

# # 26
# arr = np.random.rand(10)
# normalized = (arr - arr.min()) / (arr.max() - arr.min())
# print("Нормалізовані:", np.round(normalized, 2))

# # 27
# grades = np.array([67, 85, 90, 45, 78, 92, 88, 76])
# print("Середня оцінка:", np.round(grades.mean(), 1))
# print("Більше 80:", np.sum(grades > 80))

# # 28
# matrx = np.arange(25).reshape(5, 5)
# matrx[[0, -1]] = matrx[[-1, 0]]
# print(matrx)

# # 29
# arr = np.random.rand(100)
# print("Розкид:", np.round(arr.max() - arr.min(), 3))

# # 30
# arr = np.linspace(0, 5, 10)
# sqrt_arr = arr ** 2
# print(np.round(sqrt_arr, 2))

# # 31
# matrx = np.array([[1, 2], [3, 4], [5, 6]])
# print("Початкова:\n", matrx)
# print("Транспонована:\n", matrx.T)

# # 31
# matrx = np.diag([5, 10, 15, 20])
# print("Матриця:\n", matrx)
# print("Діагональ:", np.diag(matrx))

# # 33
# matrx = np.array([[2, 4], [7, 3]])
# det = np.linalg.det(matrx)
# print("Детермінант:", int(det))

# # 34
# matrx_a = np.array([[1, 1], [2, 3]])
# matrx_b = np.array([5, 12])
# result = np.linalg.solve(matrx_a, matrx_b)
# print("Розв’язок: x =", int(result[0]), ", y =", int(result[1]))

# # 35
# matrx_a = np.random.randint(1, 10, (3, 3))
# matrx_b = np.random.randint(1, 10, (3, 3))
# result = matrx_a @ matrx_b
# print("Результат:\n", result)

# # 36
# arr = np.random.rand(5)
# print("Було:", np.round(arr, 3))
# print("Стало:", np.round(arr, 1))

# # 37
# arr = np.random.rand(1_000_000)
# arr_mean = arr.mean()
# arr_std = arr.std()
# print("Середнє:", np.round(arr_mean, 2))
# print("Std:", np.round(arr_std, 2))

# # 38
# matrx = np.random.rand(5, 5)
# matrx_mean = matrx.mean()
# matrx_mask = np.where(matrx < matrx_mean, 0, 1)
# print(matrx_mask)

# #39
# x = np.linspace(0, 2 * np.pi, 100)
# y = np.sin(x)
# z = np.cos(x)
# plt.plot(x, y, label='sin(x)')
# plt.plot(x, z, label='cos(x)')
# plt.legend()
# plt.title("Графік синуса і косинуса")
# plt.show()
# print("Завдання 39: Графік побудовано.")

# 40
arr = np.random.rand(20)
window = np.ones(3) / 3
moving_avg = np.convolve(arr, window, mode='valid')
print("Результат:", np.round(moving_avg, 2))