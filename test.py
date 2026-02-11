# n = 234 # 2+3+4 = 9

def sumofdigits(n):
    while n > 0:
        sum = 0
        digit = sum % 10
        sum += digit
        n //= 10
    return sum

if __name__ == "__main__":
    n = 234
    print(sumofdigits(n))