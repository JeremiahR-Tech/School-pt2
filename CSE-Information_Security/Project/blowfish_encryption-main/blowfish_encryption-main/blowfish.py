import constants



# Implementation of the Blowfish algorithm using native Python 3. 
# 
# This implementation is not optimized for speed, but rather for readability 
# and simplicity. The algorithm is implemented using the pseudocode from the
# the original paper by Bruce Schneier, "Description of a New Variable-Length
# Key, 64-Bit Block Cipher (Blowfish)". The paper can be found here:
#
# https://www.schneier.com/academic/archives/1994/09/description_of_a_new.html



class Blowfish:
  def __init__(self, key):
    # Check that the key is a hex string between 32 and 448 bits
    assert len(key) % 8 == 0, "Key must be a multiple of 32 bits"
    assert len(key) >= 8, "Key must be at least 32 bits"
    assert len(key) <= 112, "Key must be at most 448 bits"

    self.key = key
    
    # Create the 18 subkeys and 4 s-boxes using the user-supplied key
    self.expand_key(key)

  def set_key(self, key):
    """
    Set the key to the input key, a hexidecimal string of length 8 to 112
    characters (32- to 448- bit integer).
    """

    self.key = key
    self.expand_key(key) # Update the subkeys and s-boxes

  def get_key(self):
    """Return the key as a hexidecimal string."""
    return self.key

  def expand_key(self, key):
    """
    Create the subkeys (P-array) and s-boxes using the user-supplied key, a
    hexidecimal string of length 8 to 112 characters (32- to 448- bit integer).
    """

    self.P = [x for x in constants.P_INIT]
    self.S = [x[:] for x in constants.S_INIT]

    # Create the initial 18 subkeys (P-array) by XORing with the input key
    for i in range(18):
      # Determine which 32-bit block of the key to use for this iteration
      block_idx = i % (len(key) // 8)
      self.P[i] = self.P[i] ^ int(key[block_idx * 8 : block_idx * 8 + 8], 16)

    # Initialize the 64-bit all-zero block
    init = 0

    # Encrypt the all-zero block with the Blowfish algorithm and P-array
    # to update the subkeys in the P-array (repeat 9 times)
    for i in range(0, len(self.P), 2):
      init = self.encrypt(init, False)
      self.P[i] = (init >> 32) & 0xffffffff
      self.P[i + 1] = init & 0xffffffff

    # Create the S-boxes using the same algorithm as above (repeat 512 times)
    for i in range(4):
      for j in range(0, len(self.S[i]), 2):
        init = self.encrypt(init, False)
        self.S[i][j] = (init >> 32) & 0xffffffff
        self.S[i][j + 1] = init & 0xffffffff

  def F(self, x):
    """
    The F function used by the Blowfish algorithm. This function is applied to
    a 32-bit block of data and produces a 32-bit output.
    """

    assert x >= 0 and x < 2 ** 32, "x must be a 32-bit integer"

    # Split the 32-bit block into four 8-bit blocks
    x0 = (x >> 24) & 0xff
    x1 = (x >> 16) & 0xff
    x2 = (x >> 8) & 0xff
    x3 = x & 0xff

    # Perform the F function (use xi as indices into the S-boxes)
    res = (self.S[0][x0] + self.S[1][x1]) % 2 ** 32
    return ((res ^ self.S[2][x2]) + self.S[3][x3]) % 2 ** 32
  
  def encrypt_decrypt(self, input, key, return_string=True):
    """
    Encrypt or decrypt the input using the input key. The input is a 16
    character hexidecimal string (64-bit integer). The key is a hexidecimal
    string of length 8 to 112 characters (32- to 448- bit integer).
    """

    if type(input) == str:
      input = int(input, 16)
      
    assert input >= 0 and input <= 2 ** 64, "input must be a 64-bit integer"

    L = input >> 32 & 0xffffffff
    R = input & 0xffffffff

    for i in range(16):
      L ^= key[i]
      R ^= self.F(L)
      L, R = R, L

    L, R = R, L
    L ^= key[17]
    R ^= key[16]

    return f"%08X%08X" % (L, R) if return_string else L << 32 | R

  def encrypt(self, plaintext, return_string=True):
    return self.encrypt_decrypt(plaintext, self.P, return_string)

  def decrypt(self, ciphertext, return_string=True):
    return self.encrypt_decrypt(ciphertext, self.P[::-1], return_string)
  
  def print_subkeys(self):
    for i in range(len(self.P)):
      print(f"Subkey %2d: %08x" % (i + 1, self.P[i]))



def main():
  # Define the plaintext and key
  plaintext_str = "a secret" # 8-character (64-bit) plaintext
  plaintext = plaintext_str.encode('utf-8').hex() # plaintext in hex
  key = "aabb09182736ccdd" # 64-bit hex key

  # Create an instance of the Blowfish class and encrypt/decrypt the plaintext
  bf = Blowfish(key)
  encrypted = bf.encrypt(plaintext)
  decrypted = bf.decrypt(encrypted)

  # Print the results
  print(f"Plaintext (ASCII):  {plaintext_str}")
  print(f"Plaintext (hex):    {plaintext.upper():0>16}")
  print(f"Encrypted (hex):    {encrypted}")
  print(f"Decrypted (hex):    {decrypted}")
  print(f"Decrypted (ASCII):  {bytes.fromhex(decrypted).decode('utf-8')}")



if __name__ == "__main__":
  main() 
