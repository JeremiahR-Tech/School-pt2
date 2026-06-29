import blowfish
from tests import *



# Unit tests for the Blowfish class.
# All tests retrieved from https://www.schneier.com/code/vectors.txt
# To run tests, use the command: python3 test.py



def test_encrypt():
  print("TEST: Blowfish correctly encrypts plaintext\n")
  passed = 0

  # Initialize the Blowfish instance with a dummy key
  bf = blowfish.Blowfish("0000000000000000")

  for idx in range(len(tests)):
    key, plaintext, ciphertext = tests[idx]

    bf.set_key(key)
    encrypted = bf.encrypt(plaintext)

    print(f"  Test %d: %s" % (idx + 1, "Passed" if encrypted == ciphertext else "Failed"))

    if encrypted == ciphertext:
      passed += 1
    else:
      print(f"    Ciphertext: {ciphertext}")
      print(f"    Encrypted: {encrypted}")

  print(f"\n  Passed {passed} out of {len(tests)} tests\n")
  return passed, len(tests)



def test_decrypt():
  print("TEST: Blowfish correctly decrypts plaintext\n")
  passed = 0

  # Initialize the Blowfish instance with a dummy key
  bf = blowfish.Blowfish("0000000000000000")

  for idx in range(len(tests)):
    key, plaintext, ciphertext = tests[idx]

    bf.set_key(key)
    decrypted = bf.decrypt(ciphertext)

    print(f"  Test %d: %s" % (idx + 1, "Passed" if decrypted == plaintext else "Failed"))

    if decrypted == plaintext:
      passed += 1
    else:
      print(f"    Plaintext: {plaintext}")
      print(f"    Decrypted: {decrypted}")

  print(f"\n  Passed {passed} out of {len(tests)} tests\n")
  return passed, len(tests)



def test():
  # Run unit tests
  unit_tests = [test_encrypt, test_decrypt]

  total_passed, total_tests = 0, 0
  results = ["-" * 70, "\nUNIT TEST RESULTS:"]

  print("\nRunning unit tests...\n")
  print("-" * 70, end="\n\n")

  for test in unit_tests:
    passed, total = test()
    total_passed += passed
    total_tests += total
    results.append(f"  {test.__name__}: Passed {passed} out of {total} tests")

  # Print overall results
  for result in results:
    print(result)

  print("\nOVERALL RESULTS:")
  print(f"  Passed {total_passed} out of {total_tests} tests\n")



if __name__ == "__main__":
  test()