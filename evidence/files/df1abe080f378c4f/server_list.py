"""Original Steam auth server-record encoding recovered from native readers.

Evidence: ../../evidence/original-auth-receive.md. This encodes records only,
not an entire LOGIN_ACK, session, encrypted frame or July server-list message.
Four-byte scalar fields preserve raw bits; LogoutTime is an opaque uint64 and
has no assumed epoch. Code has not been executed or tested.
"""

from dataclasses import dataclass
from struct import pack

from .wire import count7 as _count, string7 as _string, word32 as _word32


@dataclass(frozen=True, slots=True)
class PlayerSummary:
    name: str
    race_code: int
    class_code: int
    gender_code: int
    level: int
    last_location_id: int
    logout_time_bits: int


@dataclass(frozen=True, slots=True)
class WorldServerRecord:
    server_id: int
    name: str
    ip: str
    port: int
    max_user_count: int
    busy_rate: int
    is_last_access_flags: int = 0
    players: tuple[PlayerSummary, ...] = ()
    restricted_realms: bytes = b""


def encode_player_summary(player: PlayerSummary) -> bytes:
    """Encode the observed class/location/time/name/gender/level/race order."""
    return b"".join((
        pack("<B", player.class_code),
        _word32(player.last_location_id),
        pack("<Q", player.logout_time_bits),
        _string(player.name),
        pack("<B", player.gender_code),
        _word32(player.level),
        pack("<B", player.race_code),
    ))


def encode_world_server(record: WorldServerRecord) -> bytes:
    """Encode one original server record; flags occupy four wire bytes."""
    return b"".join((
        _word32(record.is_last_access_flags),
        _word32(record.server_id),
        _count(len(record.players)),
        b"".join(encode_player_summary(player) for player in record.players),
        _word32(record.port),
        _string(record.name),
        _count(len(record.restricted_realms)),
        record.restricted_realms,
        _word32(record.max_user_count),
        _word32(record.busy_rate),
        _string(record.ip),
    ))


def encode_login_ack(records: tuple[WorldServerRecord, ...], *, opcode: int = 11) -> bytes:
    """Complete LOGIN_ACK11 / GET_SERVERINFO_ACK21 body, without cipher/frame.

    Evidence: original-login-ack-static.md. There is no shared status/session
    prefix before the world count in this original dispatch path.
    """
    if opcode not in (11, 21):
        raise ValueError("Unsupported original server-list opcode")
    return _word32(opcode) + _count(len(records)) + b"".join(map(encode_world_server, records))


def encode_server_login_ack(server_id: int, error_code: int, key: str,
                            redirect: str = "", wait_count: int = 0) -> bytes:
    """Complete original AC_SERVER_LOGIN_ACK8, not wait-update opcode7."""
    return b"".join((_word32(8), _word32(server_id), _word32(error_code),
                     _string(key), _string(redirect), _word32(wait_count)))
