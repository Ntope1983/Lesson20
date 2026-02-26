def my_sum(*numbers):
    s = 0
    for number in numbers:
        s += int(number)
    return s

print(my_sum(1,2,3))