"""Recovered auth body transform shared by the inspected client/backend paths.

Evidence: ../../evidence/original-native-auth-addendum-login-crypto.md and the
selected CSNetLib.EncrpytBitXor decompilation. Each connection side supplies its
own recovered one-byte key. The four-byte frame length is never passed here.
No key literals are included. Execution evidence is recorded separately.
"""


def _require_byte_key(key: int) -> None:
    if not isinstance(key, int) or not 0 <= key <= 255:
        raise ValueError("The recovered XOR key must be one byte")


def encrypt_body(body: bytes, key: int) -> bytes:
    """Apply the forward swap-by-three/XOR sequence to an opaque body."""
    _require_byte_key(key)
    data = bytearray(body)
    iterations = len(data) // 3 - 1
    position = 0
    for _ in range(iterations):
        data[position], data[position + 3] = data[position + 3], data[position]
        data[position] ^= key
        data[position + 1] ^= key
        data[position + 2] ^= key
        position += 3
    return bytes(data)


def decrypt_body(body: bytes, key: int) -> bytes:
    """Apply the recovered reverse sequence, leaving unprocessed tail bytes."""
    _require_byte_key(key)
    data = bytearray(body)
    iterations = len(data) // 3 - 1
    position = iterations * 3
    for _ in range(iterations):
        data[position], data[position - 3] = data[position - 3], data[position]
        data[position] ^= key
        data[position - 1] ^= key
        data[position - 2] ^= key
        position -= 3
    return bytes(data)
