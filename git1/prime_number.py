

def is_prime(num):
    if num < 2 :
        return False
    else :
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0 :
                return False
            else :
                return True

#num = int(input("enter the number"))
#print(is_prime(num))

def find_primes(start, end):
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

prime_numbers = find_primes(1, 10)
print(prime_numbers)