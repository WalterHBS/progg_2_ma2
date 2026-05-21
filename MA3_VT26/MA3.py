""" MA3.py

Student:
Mail:
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc

def approximate_pi(n): # Ex1
    #point = []
    count_c = 0
    for p in range(n):
        x = random.uniform(-1,1)
        y = random.uniform(-1,1)        
        #point.append([x,y])
        if x**2 + y**2 <= 1:
           count_c += 1
             
    return 4 * (count_c/n), point
""""
pi_value, points = approximate_pi(5000)

inside_x = []
inside_y = []

outside_x = []
outside_y = []

for p in points:

    x = p[0]
    y = p[1]

    if x**2 + y**2 <= 1:
        inside_x.append(x)
        inside_y.append(y)

    else:
        outside_x.append(x)
        outside_y.append(y)

print(pi_value)

plt.scatter(inside_x, inside_y, color="red", s=5)
plt.scatter(outside_x, outside_y, color="blue", s=5)

plt.axis("equal")
plt.show()
"""""
def sphere_volume(n, d): #Ex2, approximation
    #n is the number of points
    # d is the number of dimensions of the sphere 
    points = [
        [random.uniform(-1,1) for _ in range(d)]
        for _ in range(n)
    ]

    inside = list(filter(
        lambda p: sum(map(lambda x: x**2, p)) <= 1,
        points
    ))

    return 2**d * len(inside)/n


def hypersphere_exact(n,d): #Ex2, real value
    #n is the number of points
    # d is the number of dimensions of the sphere 
    return m.pi**(d/2)/m.gamma(d/2 +1)

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
    with future.ProcessPoolExecutor() as ex:
        result = ex.map(sphere_volume, [n] * np, [d] * np)

    return mean(list(result))
def sphere_volume_parallel2(n,d,np=10):
    chunk = n //np
    with future.ProcessPoolExecutor() as ex:
        result = ex.map(sphere_volume, [chunk] * np, [d] * np)
        return mean(list(result))
    
def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    #Ex3
    n = 100000
    d = 11
    start = pc()
    for y in range (10):
        sphere_volume(n,d)
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    start = pc()
    sphere_volume_parallel1(n,d,np=10)
    stop = pc()
    print(f"What is parallel time? Sequential time of {d} and {n} pararell: {stop-start}")

    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    start = pc()
    sphere_volume_parallel2(n,d,np=10)
    stop = pc()
    print(f"What is parallel time? Sequential time of {d} and {n} pararell: {stop-start}")


    
    

if __name__ == '__main__':
	main()
