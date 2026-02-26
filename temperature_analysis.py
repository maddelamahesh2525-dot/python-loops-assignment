# task 01
celius = np.array([22, 25, 28, 24, 26])
fahrenheit = (celius * 1.8)+32
mean_value = np.mean(fahrenheit)

print(f"celius: {(celius)}")
print(f"fahrenheit: {(fahrenheit)}")
print(f"Average Fahrenheit: {(mean_value)}")



#task 02
arr = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
shape = arr.shape
num_elements = len(arr)
max_value = np.max(arr)
min_value = np.min(arr)
range = np.max(max_value) - np.min(min_value)
print(f"shape: {shape}")
print(f"Total elements: {num_elements}")
print(f"highest score: {(max_value)}")
print(f"Lowest score: {(min_value)}")
print(f"Range: {(range)}")



#task 03

np_array = np.arange(1, 50001)
py_list = list(range(1, 50001))


start_np = time.time()
np_sum = np.sum(np_array)
end_np = time.time()
time_np = end_np - start_np


start_py = time.time()
py_sum = sum(py_list)
end_py = time.time()
time_py = end_py - start_py


if time_np > 0:
    speedup = time_py / time_np
else:
    speedup = 0 

print(f"NumPy sum: {np_sum}")
print(f"Python sum: {py_sum}")
print(f"NumPy time: {time_np:.4f} seconds")
print(f"Python time: {time_py:.4f} seconds")

if time_np > 0:
    print(f"NumPy is {speedup:.1f}x faster")
else:
    print("NumPy was too fast to measure!")
