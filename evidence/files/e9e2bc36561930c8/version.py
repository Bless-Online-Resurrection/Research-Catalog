"""Original auth VERSION bodies from the inspected Steam build 3910747.

Server request: opcode 0, empty payload. Client reply: opcode 0 followed by
two int32 version words, observed as 500113/500113 in the native encoder.
Input/output here is clear body data; cipher and framing are separate layers.
Evidence: ../../evidence/original-auth-receive.md, section 7, and
../../evidence/original-native-auth-notes.md. Execution evidence is separate.
"""

from dataclasses import dataclass
from struct import Struct

_OPCODE = Struct("<i")
_REPLY = Struct("<iii")
OBSERVED_VERSION_PAIR = (500113, 500113)


@dataclass(frozen=True, slots=True)
class VersionReply:
    first_version: int
    second_version: int


def encode_version_request_body() -> bytes:
    return _OPCODE.pack(0)


def decode_version_reply_body(body: bytes) -> VersionReply:
    if len(body) != _REPLY.size:
        raise ValueError("Original VERSION reply must contain three int32 words")
    opcode, first, second = _REPLY.unpack(body)
    if opcode != 0:
        raise ValueError("Body is not an original VERSION reply")
    return VersionReply(first, second)
