def sieve(y):
    is_prime = [True]*(y+1)
    is_prime[0]=False
    is_prime[1]=False

    for i in range(2, int(y**0.5)+1):
        if is_prime[i]:
            for j in range(i*i, y+1, i):
                is_prime[j] = False

    return [i for i in range(2, y+1) if is_prime[i]]

def factorization(n):
    sosus = sieve(int(n**0.5))

    factors = []
    for i in sosus:
        while n != 1:
            if n%i == 0:
                n //= i
                factors.append(i)
            else: break

    if n > 1:
        factors.append(n)

    return factors

inp = int(input())

two = 0
five = 0

for i in range(1, inp+1):
    a = factorization(i)

    two+=a.count(2)
    five+=a.count(5)

print(min(two,five))