# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import random
import math

def findPrimefactors(m):
    n = m
    s = []
    while (n%2) == 0:
        s.append(2)
        n = int(n/2)

    for i in range(3, (n**2) ):
        while(n%i) == 0:
            s.append(i)
            n = int(n/i)

    if(n>2):
        s.append(n)

    return s
""" 
 Input: None
 Return: prime & primitive root
 It uses a for loop of the boolean prime array to test primes. 
 Each iteration to test if a number is a prime randomly generate 
 number between 51 to 97. Then the factors are checked for all numbers between
 2 and the random number "num". If the whole while loop for loop
 consumes and the number is prime it is appended to the prime array.
 After the primitive root is calculated and if the prime has no primitive root
 the process is redone in a while loop.
"""

def selectPrimes():
    isPrime = False
    isRoot = False
    prime = 0

    while(not isRoot):
        while (not isPrime):
            num = random.randint(51, 97)
            # check for factors
            for i in range(2, math.floor(num/2) ):
                # Check for even number and reset
                if (((num % i) == 0) and (num != i)):
                    isPrime = False
                    break
                else:
                    isPrime = True
            if isPrime:
                prime = num

        # Now the primitive root modulo of P need to be figured out
        phi = prime-1
        s = findPrimefactors(phi)

        for r in range(2,prime):
            flag = False
            for it in s:
                if( (r**( int(phi/it) ) % prime) == 1 ):
                    flag = True
                    break

            if(flag == False):
                isRoot = True
                return prime, r

def mod_inverse(e, phi):
    for d in range(3, phi):
        if (d * e) % phi == 1:
            return d

"""            
        Input: prime number (p), primitive root (r)
        Return: Private Key { X_a }, Public Key {Y_a}
"""

def genKey(p, r):
    X_a = random.randint(1, (p-2) )
    Y_a = (r**(X_a))  % p

    return X_a, Y_a

"""
    Input: int message
    Output: Ciphertext {C1, C2}
"""

def encrypt(pub_key, p, r, message):
    k = random.randint(1, (p - 1))
    K = (pub_key**k) % p
    C1 = (r**k) % p
    C2 = (K * message) % p

    return C1, C2

def decrypt(pri_key, C1, C2, p):
    K = ( C1**pri_key ) % p
    M = (C2 * (K**-1) ) % p

    return M

def main():
    p, r = selectPrimes()
    pri_key,pub_key = genKey(p, r)

    # Technically private isn't suppose to be extracted
    # This is a different scenario on the server side holding all the information
    # Bob will now encrypt

    message = random.randint(1,(p-1) )
    print(f"Bob's message: {message}")
    C1, C2 = encrypt(pub_key, p, r, message)
    M = decrypt(pri_key, C1, C2, p)

    print(f"Bob's ciphertext: { {C1}, {C2} }")
    print(f"Bob's decrypted message: {M}")

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/