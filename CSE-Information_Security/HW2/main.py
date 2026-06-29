# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import random

""" 
 Input: None
 Return: Array of two primes
 It uses a for loop of the boolean prime array to test primes. 
 Each iteration to test if a number is a prime randomly generate 
 number between 3 to 97. Then the factors are checked for all numbers between
 2 and the random number "num". If the whole while loop for loop
 consumes and the number is prime it is appended to the prime array.
"""
def selectPrimes():

    isPrimes = [False, False]
    primes = []

    for isPrime in isPrimes:
        while (not isPrime):
            num = random.randint(3, 97)
            # check for factors
            for i in range(2, num):
                # Check for even number and reset
                if (((num % i) == 0) and (num != i)):
                    isPrime = False
                    break
                else:
                    isPrime = True
            if isPrime:
                primes.append(num)

    return primes

"""
    Input: int a, int b
    Return: input of gcd
"""
def gcdExtended(a, b):


    if(a == 0):
        y = 1
        return b, 0, 1

    gcd, x1, y1 = gcdExtended(b % a, a)
    x = y1 - (b//a) * x1
    y = x1

    return gcd, x, y

def gcd(a, b):

   if(a == 0):
       return b

   return gcd(b%a, a)

def mod_inverse(e, phi):
    for d in range(3, phi):
        if(d * e) % phi == 1:
            return d

"""            
        Input: prime number array
        Return: Private Key { d }, Public Key {e, m}
        
        This function follows the key generation from Notes 9.
        It also uses the GCD custom function.
"""
def genKey(primes):
    p = primes[0]
    q = primes[1]

    m = p * q
    omega_m = (p-1) * (q-1)

    # Compute GCD of omega & e
    x = 0
    y = 0
    e = 2

    while (True):
        result, x, y = gcdExtended(omega_m,e)
        if(result == 1):
            break
        e = random.randint(2,omega_m)

    if(y < 0):
        d = omega_m + y
    else:
        d = y
    return d, e, m

"""
    Input: String message
    Output: Ciphertext
    
    The value of the plaintext is based off the length of the string
"""
def encrypt(M, e, m):

    # Computing value of message
    value = 0
    for char in list(M):
        value += (ord(char) - 33)

    # Created Cipher
    cipher = (value**e) % m

    # Algorithm to encrypt the plaintext with cipher value
    # Character + Cipher = cipher character
    C = []
    for i in range(len(M)):
        ch = M[i]
        if ch==" ":
            C.append(" ")
        elif(ch.isupper()):
            C.append( chr((ord(ch) + cipher-65) % 26 + 65) )
        else:
            C.append( chr((ord(ch) + cipher-97) % 26 + 97) )

    C = ''.join(map(str,C))

    return C, cipher, value
def decrypt(Cipher, d, m):
    M = (Cipher**d) % m

    return M
def main():
    primes = selectPrimes()
    d, e, m = genKey(primes)
    Message = "Dog"
    print(f"Message: {Message}")
    Ciphertext, cipher, M = encrypt(Message, e, m)
    print(f"Ciphertext: {Ciphertext}")
    print(f"Plaintext encrypted value (C): {cipher}")
    plaintext = decrypt(cipher, d, m)
    print(f"Plaintext value (M): {M}")
    print(f"Ciphertext decrypted (M): {plaintext}")
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
