def solution(number):
    total = 0
    for n in range(number):
        if n % 3 == 0 or n % 5 == 0:
            total +=n
    return total  