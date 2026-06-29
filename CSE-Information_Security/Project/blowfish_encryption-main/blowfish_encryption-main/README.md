# Blowfish Encryption Python Implementation

Python implementation of Blowfish encryption. This project was created for the CSE4381 Information Security course at the University of Texas at Arlington.

This implementation is based on the Blowfish paper by Bruce Schneier: [https://www.schneier.com/academic/archives/1994/09/description_of_a_new.html](https://www.schneier.com/academic/archives/1994/09/description_of_a_new.html).

## Running

```console
python3 blowfish.py
```

## Testing

Test the implementation against the author's [official test cases](https://www.schneier.com/code/vectors.txt) by running the `test.py` file:

```console
python3 test.py
```

## Usage

An example of how to use this implementation is provided in the `main()` function of the `blowfish.py` file. The following sections describe how to use the `Blowfish` class to generate subkeys, encrypt plaintext, and decrypt ciphertext.

### Key Expansion

Initialize a Blowfish object with a key, represented as a string of hexidecimal bytes, by creating a new instance of the `Blowfish` class:

```python
bf = Blowfish(key)
```

Initiating a new instance of the `Blowfish` class will automatically generate the subkeys and s-boxes from the key.

The provided key must be between 32 and 448 bits long (8 and 112 hexidecimal characters, respectively) and a multiple of 32 bits (e.g. 32 bits, 64 bits, 96 bits, etc.).

The key can be changed at any time by calling the `set_key` method, which will also automatically update the subkeys and s-boxes with the new key. The key can be retrieved by calling the `get_key` method.

### Encryption

Encrypt a plaintext message by calling the `encrypt` method with a string of hexidecimal bytes as the input plaintext:

```python
ciphertext = bf.encrypt(message)
```

The plaintext must be 64 bits long (16 hexidecimal characters). The encrypted ciphertext will then be returned as a string of hexidecimal bytes.

### Decryption

Decrypt an encrypted ciphertext by calling the `decrypt` method with a string of hexidecimal bytes as the input ciphertext:

```python
message = bf.decrypt(ciphertext)
```

The ciphertext must be 64 bits long (16 hexidecimal characters). The decrypted plaintext message will then be returned as a string of hexidecimal bytes.

## Authors

Quynh Nguyen
