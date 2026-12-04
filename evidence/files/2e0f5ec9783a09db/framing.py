"""Length envelope recovered from original Bless Online and July auth code.

Evidence: ../../evidence/original-native-auth-notes.md and
../../evidence/july-auth-static-notes.md. The prefix is a signed little-endian
int32 body length, excluding its own four bytes. A body is opaque here: cipher
selection, opcode translation and payload serialization belong to later layers.
Execution evidence is recorded separately in the scenario reports.
"""

from struct import Struct

MAX_BODY_LENGTH = 1_048_576
_LENGTH = Struct("<i")


class FramingError(ValueError):
    """A frame length is outside the recovered receiver limits."""


def encode_frame(body: bytes) -> bytes:
    """Prefix an already prepared body, including any opcode/cipher output."""
    size = len(body)
    if not 1 <= size <= MAX_BODY_LENGTH:
        raise FramingError(f"Body length outside 1..{MAX_BODY_LENGTH}: {size}")
    return _LENGTH.pack(size) + body


class FrameDecoder:
    """Collect complete opaque bodies from successive TCP chunks.

    One instance belongs to one connection. A framing error discards its
    buffered data; the caller must close that connection. No resynchronization
    rule, encryption rule or session behavior is assumed.
    """

    def __init__(self) -> None:
        self._buffer = bytearray()
        self._body_length: int | None = None

    def feed(self, chunk: bytes) -> list[bytes]:
        self._buffer.extend(chunk)
        bodies: list[bytes] = []
        while True:
            if self._body_length is None:
                if len(self._buffer) < _LENGTH.size:
                    break
                size = _LENGTH.unpack_from(self._buffer)[0]
                if not 1 <= size <= MAX_BODY_LENGTH:
                    self._buffer.clear()
                    raise FramingError(
                        f"Body length outside 1..{MAX_BODY_LENGTH}: {size}"
                    )
                del self._buffer[:_LENGTH.size]
                self._body_length = size
            size = self._body_length
            if len(self._buffer) < size:
                break
            bodies.append(bytes(self._buffer[:size]))
            del self._buffer[:size]
            self._body_length = None
        return bodies

    def finish(self) -> None:
        """Report an incomplete length or body at the end of a stream."""
        if self._body_length is not None or self._buffer:
            raise FramingError("Stream ended inside a frame")
