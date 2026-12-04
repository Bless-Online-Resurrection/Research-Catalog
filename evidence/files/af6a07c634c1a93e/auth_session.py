"""Local original-client auth prototype; safe event logs, no raw credentials.

Recovered wire schemas: evidence/original-login-ack-static.md.
One local development account is accepted; this is not an official auth service.
World listener performs the independently recovered VERSION exchange. Further
world replies are added only after their original readers are recovered.
"""

import argparse
import asyncio
from admin_bootstrap import start_admin_panel, bind_admin_transport
from datetime import datetime, timezone
from dataclasses import replace
import json
import os
from pathlib import Path
import secrets
import sqlite3
import time
import traceback
from struct import unpack

from bless_protocol.bitxor import decrypt_body, encrypt_body
from bless_protocol.framing import MAX_BODY_LENGTH, encode_frame
from bless_protocol.server_list import WorldServerRecord, encode_login_ack, encode_server_login_ack
from bless_protocol.version import OBSERVED_VERSION_PAIR, decode_version_reply_body, encode_version_request_body
from bless_protocol.wire import Reader
from bless_protocol.world_messages import (encode_login_ack as encode_world_login_ack,
                                           encode_login_failed, encode_ping_ack,
                                           encode_logoff_ack, encode_restart_ack)
from bless_protocol.world_framing import encode_server_world_frame
from bless_protocol.characters import (decode_create_request, encode_character_list,
                                       encode_create_ack, encode_create_error,
                                       decode_remove_request, encode_remove_ack, encode_remove_error)
from character_store import CharacterStore, CreationError, CLASSES, DATA, NS, DEFAULT_BACKUP_ROOT
from arena_reward_store import ArenaRewardStore
from arena_return_store import ArenaReturnStore
from gem_store import GemStore
from account_store import AccountStore
from local_launch_profiles import LocalLaunchProfiles
from local_process_launch import LocalProcessLaunches
from world_players import WorldPlayers
from arena_protocol import ArenaProtocol
from specialization_store import SpecializationStore
from world_entry_data import WorldEntryData
from world_movement import Movement, CONTROLLED_MOTION
from world_warp import WorldWarp
from world_sessions import AccountReservations, CharacterReservations
from starter_campaign import StarterContent, StarterSession
from ranger_focus_store import RangerFocusConfig
from mana_store import ManaRegenSchedule
from paladin_mana import PaladinManaRegenSchedule
from world_frame_failure import WorldFrameFailure
from bless_protocol.movement import (decode_move, encode_warp_finished,
                                     decode_sprint_request, encode_sprint_start)
from bless_protocol.world_entry import (decode_select_request, encode_select_ack,
                                        encode_select_error, decode_enter_request, encode_enter_ack,
                                        decode_environment_request, encode_environment_ack,
                                        decode_client_exit, decode_logoff_request, decode_restart_request)
from bless_protocol.player_environment import (ENVIRONMENT_UPDATES, decode_environment_update,
                                                encode_player_environment)


def now():
    return datetime.now(timezone.utc).isoformat()


def calendar_filetime():
    delta = datetime.now(timezone.utc) - datetime(1601, 1, 1, tzinfo=timezone.utc)
    return ((delta.days * 86400 + delta.seconds) * 1000000 + delta.microseconds) * 10


def save(path, value):
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)


def safe_traceback(error):
    return [dict(file=Path(frame.filename).name, line=frame.lineno, function=frame.name)
            for frame in traceback.extract_tb(error.__traceback__)]


async def run(args):
    characters = CharacterStore(backup_root=args.backup_root)
    try:
        snapshot = (characters.backup_root
                    / (datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-") + secrets.token_hex(4) + ".sqlite3"))
        characters.backup(snapshot)
        return await run_session(args, characters)
    finally:
        characters.close()


async def run_session(args, characters):
    profile_file = getattr(args, 'launch_profile_file', None)
    launch_profiles = LocalLaunchProfiles.load(profile_file) if profile_file is not None else None
    process_directory = getattr(args, 'launch_process_directory', None)
    process_launches = (LocalProcessLaunches(process_directory, args.client_executable)
                        if process_directory is not None else None)
    world_data = WorldEntryData()
    # Explicit temporary local policy authorized by the author; not a claim
    # about the original retail RangerFocus maximum or recovery rule.
    ranger_focus_config = RangerFocusConfig(
        capacity=100, initial_amount=100, class_type_wire=3,
        dependency_actor=0, current_state_wire=0)
    # Temporary empirical rule authorized for MagePedik only. The video
    # shows +34 MP ticks on a fully equipped, food-buffed Mage; this is not a
    # recovered base or general Mage stat formula.
    mana_regen_schedule = ManaRegenSchedule(
        period_seconds=1.0, amount_per_tick=34, character_names=("MagePedik",))
    paladin_mana_regen_schedule = PaladinManaRegenSchedule()
    starter_content = StarterContent(characters, connection_timeout=args.connection_timeout,
                                     ranger_focus_config=ranger_focus_config,
                                     mana_regen_schedule=mana_regen_schedule,
                                     paladin_mana_regen_schedule=paladin_mana_regen_schedule)
    starter_content.world_players = WorldPlayers(starter_content)
    starter_content.arena_protocol = ArenaProtocol(starter_content)
    accounts = AccountStore(characters)
    starter_content.specialization_store = SpecializationStore(characters, starter_content.data)
    starter_content.store.specialization_store = starter_content.specialization_store
    starter_content.store.post_cap_quest_to_sp = True  # Documented local1:1 post-cap quest rule.
    starter_content.arena_rewards = ArenaRewardStore(
        characters, starter_content.arenas.rules,
        cp_bonus_percent=starter_content.arena_combat_point_percent,
        rxp_bonus_percent=starter_content.arena_rank_experience_percent,
        mode_rules=tuple(rule for cid, rule in starter_content.arenas.rules_by_cid.items()
                         if cid != starter_content.arenas.rules.colosseum_cid))
    starter_content.arenas.reward_store = starter_content.arena_rewards
    starter_content.arena_returns = ArenaReturnStore(
        characters, starter_content.arenas.rules,
        mode_rules=tuple(rule for cid, rule in starter_content.arenas.rules_by_cid.items()
                         if cid != starter_content.arenas.rules.colosseum_cid),
        life_store=starter_content.life_store,
        cycle_stores=(starter_content.enhancement_store, starter_content.darkness_store,
                      starter_content.dark_phase_store))
    starter_content.arenas.return_store = starter_content.arena_returns
    starter_content.gem_store = GemStore(characters, starter_content.gem_rules,
        starter_content.store.item_parameters,
        bag_slots=int(starter_content.data.inventory_constants['inventory_free_slot_count']))
    if launch_profiles is None:
        accounts.require_enabled(1)
    else:
        for profile in launch_profiles.profiles.values():
            accounts.require_enabled(profile.account_id)
    key = json.loads(args.key_file.read_text(encoding="utf-8-sig"))["xor_key"]
    if not isinstance(key, int) or not 0 <= key <= 255:
        raise ValueError("Invalid local auth key")
    world_key_file = args.key_file.parents[1] / "world-handshake/local-original-world-key.json"
    world_key = json.loads(world_key_file.read_text(encoding="utf-8-sig"))["xor_key"]
    if not isinstance(world_key, int) or not 0 <= world_key <= 255:
        raise ValueError("Invalid local world key")
    result = {"scope": "persistent local original lobby and world-entry server",
              "pid": os.getpid(),
              "started_utc": now(), "bind": f"127.0.0.1:{args.auth_port}",
              "world_bind": f"127.0.0.1:{args.world_port}",
              "status": "starting", "events": [], "raw_payloads_saved": False}
    records = (WorldServerRecord(server_id=1, name="127.0.0.1", ip="127.0.0.1", port=args.world_port,
                                 max_user_count=100, busy_rate=1, is_last_access_flags=1),)
    launcher_records = tuple(replace(record, ip="127.0.0.2") for record in records)
    tickets = {}
    # Account ownership is separate from character reservations. One account
    # cannot open another World session by selecting a different character.
    # The existing local account is1 until distinct account authentication is
    # implemented; launching another process never creates another identity.
    account_world_owners = AccountReservations()
    connections = set()
    handlers = set()
    party_maintenance_task = None
    arena_clock_tasks = {}
    reservations = CharacterReservations()
    starter_content.arena_account_reservations = account_world_owners
    starter_content.arena_character_reservations = reservations
    log_file = args.result_file.with_suffix(".jsonl")

    def event(kind, **fields):
        entry = {"utc": now(), "kind": kind, **fields}
        with log_file.open("a", encoding="utf-8") as output:
            output.write(json.dumps(entry, ensure_ascii=False) + "\n")
        result["events"].append(entry)
        result["events"] = result["events"][-200:]
        result["last_event"] = kind
        save(args.result_file, result)

    for recovery in starter_content.arena_rewards.recover_pending():
        event('arena_reward_recovery', **recovery)

    def check_version(body):
        version = decode_version_reply_body(body)
        if (version.first_version, version.second_version) != OBSERVED_VERSION_PAIR:
            raise ValueError("Unsupported client version")
        return version

    def require(condition):
        if not condition:
            raise ValueError("Invalid session sequence or key")

    async def close_connection(writer):
        connections.discard(writer)
        writer.close()
        try:
            await asyncio.wait_for(writer.wait_closed(), timeout=5)
        except (ConnectionError, OSError, asyncio.TimeoutError):
            pass

    async def send(writer, body, description, channel="auth", packet_key=None, on_written=None,
                   before_write=None):
        encrypted = encrypt_body(body, key if packet_key is None else packet_key)
        frame = encode_server_world_frame(encrypted) if channel == "world" else encode_frame(encrypted)
        if before_write is not None and not before_write():
            return False
        try:
            writer.write(frame)
        except Exception as error:
            if channel == "world":
                raise WorldFrameFailure("write", transport_error=True) from error
            raise
        if on_written is not None:
            try:
                on_written()
            except Exception as error:
                if channel == "world":
                    raise WorldFrameFailure("on_written", transport_error=False) from error
                raise
        try:
            await writer.drain()
        except Exception as error:
            if channel == "world":
                raise WorldFrameFailure("drain", transport_error=True) from error
            raise
        event(channel + "_sent", message=description, opcode=unpack("<i", body[:4])[0], body_length=len(body))

    async def receive(reader, packet_key=None, channel="auth"):
        prefix = await asyncio.wait_for(reader.readexactly(4), timeout=args.connection_timeout)
        size = unpack("<i", prefix)[0]
        if not 4 <= size <= MAX_BODY_LENGTH:
            raise ValueError("Invalid original body length")
        encrypted = await asyncio.wait_for(reader.readexactly(size), timeout=30)
        return decrypt_body(encrypted, key if packet_key is None else packet_key)

    async def maintain_parties():
        try:
            await starter_content.party_protocol.expire()
            await starter_content.faith_auras.refresh()
            await starter_content.world_players.maintain()
            await starter_content.arena_protocol.maintain()
        except Exception as error:
            event("party_maintenance_error", error_type=type(error).__name__)

    async def auth(reader, writer, *, launcher_account=None):
        handlers.add(asyncio.current_task())
        session_id = secrets.token_hex(8)
        state = "version"
        issued_ticket = None
        authenticated_account = None
        authenticated_launch = None
        connections.add(writer)
        event("auth_connected", session_id=session_id)
        try:
            await send(writer, encode_version_request_body(), "AC_VERSION_REQ")
            while True:
                body = await receive(reader)
                fields = Reader(body)
                opcode = fields.int32()
                event("auth_received", opcode=opcode, body_length=len(body))
                if characters.database_quarantined:
                    event("auth_rejected_database_owner_quarantined", opcode=opcode)
                    return
                if opcode == 0:
                    require(state == "version")
                    version = check_version(body)
                    state = "login"
                    event("version_received", versions=[version.first_version, version.second_version])
                elif opcode == 11:
                    require(state == "login")
                    values = [fields.string7() for _ in range(3)]
                    fields.finish()
                    event("login_received", field_utf16_bytes=[len(v.encode("utf-16-le", errors="surrogatepass")) for v in values])
                    if launcher_account is not None:
                        require(not values[0] and not values[1])
                        authenticated_account = launcher_account
                    elif process_launches is not None:
                        require(not values[0] and not values[1])
                        launch = process_launches.resolve_launch(
                            writer.get_extra_info('peername'), writer.get_extra_info('sockname'), launch_profiles)
                        authenticated_account = launch.account_id if launch is not None else 1
                        if launch is not None and launch.character is not None:
                            require(characters.for_account(authenticated_account).find_character(launch.character)
                                    is not None)
                            authenticated_launch = launch
                    elif launch_profiles is not None:
                        require(not values[1])
                        authenticated_account = launch_profiles.consume(values[0])
                    else:
                        require(not values[0] and not values[1])
                        authenticated_account = 1
                    accounts.require_enabled(authenticated_account)
                    del values
                    if (account_world_owners.is_reserved(authenticated_account)
                            or account_world_owners.is_gated(authenticated_account)):
                        event("account_login_rejected", account_id=authenticated_account, reason="account_in_use")
                        return
                    await send(writer, encode_login_ack(launcher_records if launcher_account is not None else records),
                               "AC_LOGIN_ACK")
                    state = "server_selection"
                elif opcode == 8:
                    require(state == "server_selection")
                    server_id = fields.int32()
                    fields.finish()
                    event("server_login_received", server_id=server_id)
                    if (account_world_owners.is_reserved(authenticated_account)
                            or account_world_owners.is_gated(authenticated_account)):
                        event("account_login_rejected", account_id=authenticated_account, reason="account_in_use")
                        # Exact AC_SERVER_LOGIN_ACK8 and ELoginServerError_Deny1.
                        # No World key is issued and the existing owner is kept.
                        await send(writer, encode_server_login_ack(server_id, 1),
                                   "AC_SERVER_LOGIN_ACK")
                        return
                    # Tickets survive Auth disconnect until World claims them.
                    current_time = time.monotonic()
                    for ticket, previous_ticket in tuple(tickets.items()):
                        if (previous_ticket[0] <= current_time or server_id == 1 and launcher_account is not None
                                and previous_ticket[4] and previous_ticket[2] == launcher_account):
                            del tickets[ticket]
                    if server_id == 1:
                        issued_ticket = secrets.token_hex(16)
                        tickets[issued_ticket] = (current_time + 120, session_id, authenticated_account,
                                                  authenticated_launch, launcher_account is not None)
                    await send(writer, encode_server_login_ack(server_id, 0 if server_id == 1 else 1,
                                                              issued_ticket if server_id == 1 else ""),
                               "AC_SERVER_LOGIN_ACK")
                    if server_id == 1:
                        state = "world_handoff"
                else:
                    event("unsupported_auth_opcode", opcode=opcode)
                    break
        except asyncio.IncompleteReadError:
            event("auth_closed")
        except asyncio.TimeoutError:
            event("auth_receive_timeout")
        except Exception as error:
            event("auth_error", error_type=type(error).__name__)
        finally:
            await close_connection(writer)
            handlers.discard(asyncio.current_task())
            event("auth_disconnected", session_id=session_id, state=state)

    async def world(reader, writer, *, launcher_account=None):
        handlers.add(asyncio.current_task())
        connection_id = secrets.token_hex(8)
        state = "version"
        selected_character = None
        selected_request = None
        reserved_character_id = None
        account_id = None
        session_characters = None
        selected_world = None
        movement = None
        loading_moves = 0
        starter = None
        transfer_complete = asyncio.Event()
        transfer_complete.set()
        selection_stage = None
        logoff_requested = False
        has_restarted = False
        character_cleanup_result = None
        preferred_character = None
        async def warp_send(payload, description):
            await send(writer, payload, description, 'world', world_key,
                       on_written=warp.mark_sent if description == 'SC_TELEPORT_REP_CORRECTION' else None)
        warp = WorldWarp(warp_send, args.connection_timeout)
        warp_moves = 0

        async def cleanup_character():
            nonlocal reserved_character_id, character_cleanup_result
            if character_cleanup_result is not None:
                return character_cleanup_result
            character_cleanup_result = False
            cleanup_ok = False
            try:
                if starter is not None:
                    await starter.close()
                cleanup_ok = True
            except Exception as error:
                event('world_session_cleanup_error', connection_id=connection_id,
                      error_type=type(error).__name__)
            finally:
                try:
                    if state == 'in_world' and selected_character is not None:
                        if movement is not None:
                            movement.flush(session_characters, force=True)
                        session_characters.world_logout(selected_character['id'], calendar_filetime())
                except Exception as error:
                    cleanup_ok = False
                    event('world_logout_storage_error', error_type=type(error).__name__)
                finally:
                    if reserved_character_id is not None:
                        if cleanup_ok:
                            reservations.release(reserved_character_id, writer)
                            event('character_reservation_released', character_id=reserved_character_id,
                                  connection_id=connection_id)
                            reserved_character_id = None
                        else:
                            event('character_reservation_retained', character_id=reserved_character_id,
                                  connection_id=connection_id, reason='cleanup_incomplete')
            character_cleanup_result = cleanup_ok
            return cleanup_ok

        connections.add(writer)
        event("world_connected", connection_id=connection_id)
        try:
            if args.world_version_delay:
                event("world_wait_before_version", delay_seconds=args.world_version_delay)
                await asyncio.sleep(args.world_version_delay)
                if reader.at_eof():
                    event("world_closed_before_version_request")
                    return
            await send(writer, encode_version_request_body(), "SC_VERSION_REQ", "world", world_key)
            while True:
                selection_stage = None
                remaining = warp.remaining()
                body = (await receive(reader, world_key, "world") if remaining is None else
                        await asyncio.wait_for(receive(reader, world_key, 'world'), timeout=remaining))
                opcode = Reader(body).int32()
                operator_select_name = None
                if characters.database_quarantined:
                    event("world_rejected_database_owner_quarantined", opcode=opcode)
                    return
                if opcode != 382:
                    event("world_received", opcode=opcode, body_length=len(body))
                scope = getattr(starter, '_arena_action_scope', None) if starter is not None else None
                if (scope is not None and getattr(scope, 'private_faulted', False)
                        and opcode not in (233, 521, 685, 846)):
                    continue
                if preferred_character is not None and opcode in (475, 901, 912):
                    raise ValueError('Explicit character launch requires its initial list request')
                if opcode == 309 and preferred_character is not None:
                    require(state == 'lobby')
                    selection = Reader(body)
                    selection.int32()
                    selection.finish()
                    operator_select_name, preferred_character = preferred_character, None
                    event('operator_character_selection_requested', connection_id=connection_id)
                if opcode == 0:
                    require(state == "version")
                    version = check_version(body)
                    state = "login"
                    event("world_version_received", versions=[version.first_version, version.second_version])
                elif opcode == 138:
                    require(state == "login")
                    login_fields = Reader(body)
                    login_fields.int32()
                    server_key = login_fields.string7()
                    auth_key = login_fields.string7()
                    login_fields.finish()
                    matched = next((ticket for ticket in tickets
                                    if secrets.compare_digest(ticket.encode("utf-8"), server_key.encode("utf-8"))), None)
                    ticket_data = tickets.get(matched)
                    valid = (ticket_data is not None and ticket_data[0] > time.monotonic()
                             and ticket_data[4] == (launcher_account is not None)
                             and (launcher_account is None or ticket_data[2] == launcher_account))
                    event("world_login_received", server_key_matches=valid,
                          field_utf16_bytes=[len(server_key.encode("utf-16-le")), len(auth_key.encode("utf-16-le"))])
                    del server_key, auth_key
                    require(valid)
                    del tickets[matched]
                    launch = ticket_data[3]
                    if launch is not None:
                        require(process_launches is not None and process_launches.matches_connection(
                            writer.get_extra_info('peername'), writer.get_extra_info('sockname'), launch))
                        preferred_character = launch.character
                    account_id = ticket_data[2]
                    accounts.require_enabled(account_id)
                    if not account_world_owners.acquire(account_id, writer):
                        event("account_login_rejected", account_id=account_id,
                              connection_id=connection_id, reason="account_in_use")
                        await send(writer, encode_login_failed(3),
                                   "SC_LOGIN_ACK_FAILED", "world", world_key)
                        return
                    # Synchronous claim before the first await: two outstanding
                    # valid Auth tickets cannot both enter the same account.
                    session_characters = characters.for_account(account_id)
                    event("account_session_claimed", account_id=account_id,
                          connection_id=connection_id)
                    state = "lobby"
                    event("world_authenticated", connection_id=connection_id, session_id=ticket_data[1])
                    await send(writer, encode_world_login_ack(server_time_filetime=calendar_filetime()),
                               "SC_LOGIN_ACK", "world", world_key)
                elif opcode == 309 and operator_select_name is None:
                    require(state == "lobby")
                    selection = Reader(body)
                    selection.int32()
                    selection.finish()
                    event("character_list_requested")
                    if args.character_list_delay and not has_restarted:
                        event("character_list_wait", delay_seconds=args.character_list_delay)
                        await asyncio.sleep(args.character_list_delay)
                    saved_characters = session_characters.list_characters()
                    await send(writer, encode_character_list(saved_characters), "SC_SELECT_PC_DATA_LIST_ACK", "world", world_key)
                    event("character_list_sent", count=len(saved_characters))
                elif opcode == 475:
                    require(state == "lobby")
                    try:
                        request = decode_create_request(body)
                    except ValueError:
                        event("character_create_rejected", reason="malformed_request", error_code=2)
                        await send(writer, encode_create_error(2), "SC_CREATE_PC_ACK_FAILED", "world", world_key)
                        continue
                    event("character_create_requested", race=request.race,
                          character_class=request.character_class, gender=request.gender,
                          customize_bytes=len(request.customize),
                          purchase_count=len(request.purchases), environment_count=len(request.environment))
                    try:
                        saved_characters, character_id, repeated = session_characters.create(request, body)
                    except CreationError as error:
                        event("character_create_rejected", reason=error.reason, error_code=error.code)
                        await send(writer, encode_create_error(error.code), "SC_CREATE_PC_ACK_FAILED", "world", world_key)
                    except sqlite3.Error as error:
                        event("character_create_storage_error", error_type=type(error).__name__)
                        await send(writer, encode_create_error(6), "SC_CREATE_PC_ACK_FAILED", "world", world_key)
                    else:
                        event("character_create_committed", character_id=character_id,
                              repeated=repeated, character_count=len(saved_characters))
                        await send(writer, encode_create_ack(saved_characters), "SC_CREATE_PC_ACK", "world", world_key)
                elif opcode == 901:
                    require(state == "lobby")
                    try:
                        name = decode_remove_request(body)
                    except ValueError:
                        event("character_remove_rejected", reason="malformed_request", error_code=2)
                        await send(writer, encode_remove_error(2, ""), "SC_REMOVE_PC_ACK_FAILED", "world", world_key)
                        continue
                    try:
                        saved_characters, character_id, snapshot = session_characters.remove(
                            name, is_in_use=reservations.is_reserved)
                    except CreationError as error:
                        event("character_remove_rejected", reason=error.reason, error_code=error.code)
                        await send(writer, encode_remove_error(error.code, name), "SC_REMOVE_PC_ACK_FAILED", "world", world_key)
                    except (sqlite3.Error, OSError) as error:
                        event("character_remove_storage_error", error_type=type(error).__name__)
                        await send(writer, encode_remove_error(6, name), "SC_REMOVE_PC_ACK_FAILED", "world", world_key)
                    else:
                        event("character_remove_committed", character_id=character_id,
                              character_count=len(saved_characters), backup_file=str(snapshot))
                        await send(writer, encode_remove_ack(saved_characters), "SC_REMOVE_PC_ACK", "world", world_key)
                elif opcode == 912 or operator_select_name is not None:
                    if state == "loading_world" and selected_character is not None:
                        # A repeated Start can already be queued behind the
                        # accepted selection. Keep its one pending world entry;
                        # do not prepare again or resend the native selection ACK.
                        require(decode_select_request(body) == selected_request)
                        event("character_select_repeat_ignored", connection_id=connection_id,
                              character_id=selected_character["id"])
                        continue
                    require(state == "lobby")
                    character_cleanup_result = None
                    try:
                        selection_stage = "select.decode"
                        if operator_select_name is None:
                            name, requested_tutorial = decode_select_request(body)
                        else:
                            name, requested_tutorial = operator_select_name, False
                        selection_stage = "select.find_character"
                        candidate = session_characters.find_character(name)
                        if candidate is None:
                            raise CreationError(2, "unknown_character")
                        selection_stage = "select.reserve"
                        if not reservations.acquire(candidate["id"], writer):
                            raise CreationError(2, "character_in_use")
                        reserved_character_id = candidate["id"]
                        event("character_reserved", character_id=reserved_character_id,
                              connection_id=connection_id)
                        selection_stage = "select.arena_recovery"
                        await starter_content.arena_protocol.prepare_private_duel_reentry(
                            candidate['id'], account_id)
                        recovered = starter_content.arenas.recover_orphaned_position(
                            candidate['id'], account_id, starter_content.sessions)
                        if recovered is not None:
                            event('arena_orphaned_position_recovered', character_id=candidate['id'],
                                  account_id=account_id, map_id=recovered['map_id'])
                        selection_stage = "select.prepare_world"
                        selected_character, selected_world = session_characters.prepare_world(name, world_data.spawn)
                        selection_stage = "select.prepare_bundle"
                        bundle = starter_content.prepare(selected_character)
                        if (bundle is None and CLASSES.get(selected_character['character_class'])
                                in starter_content.class_openings):
                            raise ValueError('Supported class requires a complete campaign bundle')
                        if bundle is not None:
                            selected_world = bundle["world"]
                        selection_stage = "select.world_values"
                        values = world_data.values(selected_character, selected_world)
                        selection_stage = "select.selection_payload"
                        trailer = starter_content.selection(values, bundle) if bundle is not None else None
                        selection_stage = "select.session_construct"
                        async def starter_send(payload, description, *, on_written=None, before_write=None):
                            return await send(writer, payload, description, "world", world_key,
                                              on_written=on_written, before_write=before_write)
                        def retire_starter_transport():
                            writer.close()
                        def starter_disconnect():
                            writer.close()
                            task = asyncio.create_task(close_connection(writer))
                            handlers.add(task)
                            task.add_done_callback(handlers.discard)
                            return task
                        starter = (StarterSession(starter_content, selected_character, bundle,
                                                  selected_world, starter_send, event, entry_values=values,
                                                  world_warp=warp, disconnect=starter_disconnect,
                                                  retire_transport=retire_starter_transport)
                                   if bundle is not None else None)
                        if starter is not None:
                            selection_stage = "select.prepare_parameters"
                            starter.prepare_entry_parameters(values)
                        selection_stage = "select.encode_ack"
                        response = encode_select_ack(values, selected_world["login_count"] + 1, trailer)
                        if starter is not None:
                            starter._skill_request_connection_id = connection_id
                            selection_stage = "select.bind_admin_transport"
                            bind_admin_transport(starter, writer)
                            async def transfer_failed():
                                await close_connection(writer)

                            async def transfer_world(destination):
                                if not starter_content.sessions.is_current(starter) or warp.pending:
                                    raise ValueError('World transfer owner is unavailable')
                                bots = getattr(starter_content, 'bot_scenarios', None)
                                if bots is not None and bots.active is not None and starter in bots.active.members:
                                    await bots.leave(starter, disconnected=False)
                                starter.world_warp_pending = True
                                starter.arena_admission_pending = (
                                    destination.get('instance_id') is not None
                                    and getattr(starter, '_arena_action_scope', None) is None)
                                transfer_complete.clear()
                                try:
                                    await starter.cancel_skill()
                                    await starter._application_done.wait()
                                    await starter.retire_ranger_placements()
                                    starter.chain.clear()
                                    if starter._movement is not None:
                                        starter._movement.end_rush()
                                    starter_content.world_npcs.detach(starter)
                                    starter_content.visibility.queue_hide(starter, event)
                                    if not hasattr(starter, '_field_npcs'):
                                        starter._field_npcs = starter.npcs
                                    starter.npcs = ({} if destination['map_id'] == starter_content.arenas.rules.map_id
                                                    else starter._field_npcs)
                                    selected_world.update(destination)
                                    if 'instance_id' not in destination:
                                        selected_world.pop('instance_id', None)
                                    movement.last_move = None
                                    movement.moving = False
                                    movement.distance_credit = 0
                                    movement.dirty = True
                                    starter.spawned = False
                                    await warp.request(selected_world)
                                    await asyncio.wait_for(transfer_complete.wait(), args.connection_timeout)
                                    starter.world_warp_pending = False
                                    if starter_content.world_npcs.key(starter) in starter_content.world_npcs.public_scenarios:
                                        await starter_content.world_npcs.snapshot(starter)
                                    if (starter_content.sessions.is_current(starter)
                                            and not starter.dead and starter.spawned):
                                        starter.start_mana_clock()
                                except BaseException:
                                    await close_connection(writer)
                                    raise

                            starter.world_transfer = transfer_world
                            starter.world_transfer_failed = transfer_failed
                    except (ValueError, CreationError) as error:
                        if reserved_character_id is not None:
                            reservations.release(reserved_character_id, writer)
                            reserved_character_id = None
                        selected_character = selected_world = None
                        event("character_select_rejected", error_type=type(error).__name__,
                              reason=error.reason if isinstance(error, CreationError) else "invalid_selection",
                              stage=selection_stage, traceback=safe_traceback(error))
                        # Exact ESelectPlayerErrorCode/export5368:2 means
                        # PreCharacterError, not an already occupied character.
                        # No dedicated busy code exists; use InternalError1
                        # instead of falsely asking the user to create a PC.
                        failure = (2 if isinstance(error, CreationError)
                                   and error.reason == "unknown_character" else 1)
                        selection_stage = "select.reject_send"
                        await send(writer, encode_select_error(failure), "SC_SELECT_PC_ACK_FAILED", "world", world_key)
                    except (sqlite3.Error, OSError) as error:
                        if reserved_character_id is not None:
                            reservations.release(reserved_character_id, writer)
                            reserved_character_id = None
                        selected_character = selected_world = None
                        event("character_select_storage_error", error_type=type(error).__name__)
                        selection_stage = "select.storage_error_send"
                        await send(writer, encode_select_error(1), "SC_SELECT_PC_ACK_FAILED", "world", world_key)
                    else:
                        selected_request = (name, requested_tutorial)
                        state = "loading_world"
                        selection_stage = "select.ack_send"
                        event("character_selected", character_id=selected_character["id"],
                              map_id=selected_world["map_id"], spawn_source=selected_world["spawn_source"],
                              requested_tutorial=requested_tutorial, tutorial_implemented=False)
                        await send(writer, response, "SC_SELECT_PC_ACK", "world", world_key)
                        selection_stage = None
                    if operator_select_name is not None and state != 'loading_world':
                        return  # A failed explicit launch must not choose another character.
                elif opcode == 596:
                    require(state in ("loading_world", "in_world") and selected_character is not None)
                    decode_enter_request(body)
                    if state == "loading_world":
                        session_characters.enter_world(selected_character["id"])
                        state = "in_world"
                        movement = Movement(selected_character, selected_world,
                                            float(world_data.physics["full_run_forward_speed"]) * 20)
                        if starter is not None:
                            starter.bind_movement(movement)
                    # ACK596 rebuilds the native key cache; load its saved bindings first.
                    pairs, settings_string = starter_content.player_settings.load(
                        account_id, selected_character['id'])
                    await send(writer, encode_player_environment(pairs, settings_string),
                               'SC_ENVIRONMENT_REP', 'world', world_key)
                    await send(writer, encode_enter_ack(selected_world), "SC_ENTER_WORLD_ACK", "world", world_key)
                    completed = warp.complete_enter() if warp.pending else False
                    if starter is not None:
                        await starter.enter()
                    else:
                        pairs, settings_string = starter_content.player_settings.load(
                            account_id, selected_character['id'])
                        await send(writer, encode_player_environment(pairs, settings_string),
                                   'SC_ENVIRONMENT_REP', 'world', world_key)
                    if completed or not warp.pending:
                        transfer_complete.set()
                    event("world_enter_ack_sent", character_id=selected_character["id"], map_id=selected_world["map_id"],
                          visible_world_confirmed=False)
                elif opcode == 382:
                    require(state in ("loading_world", "in_world") and selected_character is not None)
                    move = decode_move(body)
                    # The original client starts reporting its local pawn before
                    # CS_ENTER_WORLD_REQ. Keep the selected spawn authoritative
                    # until 596 completes; these reports must not close World.
                    if state == "loading_world":
                        loading_moves += 1
                        if loading_moves == 1:
                            event("movement_during_loading", connection_id=connection_id,
                                  character_id=selected_character["id"], body_length=len(body))
                        continue
                    require(movement is not None)
                    if (warp.pending or (starter is not None and (
                            getattr(starter, 'world_warp_pending', False)
                            or getattr(starter, 'arena_admission_pending', False)))):
                        warp_moves += 1
                        if warp_moves == 1:
                            event('movement_during_warp', character_id=selected_character['id'],
                                  generation=warp.generation)
                        continue
                    rejection, stopped = (starter.accept_movement(move) if starter is not None
                                          else movement.accept(move))
                    if not rejection and starter is not None:
                        starter.replicate_movement()
                        await starter.on_movement()
                    current = time.monotonic()
                    # Expected locomotion during hard control or a skill lock
                    # has already been rejected without accepting position or
                    # granting movement credit. Do not turn it into a full
                    # world transfer; invalid SID/coordinates/physics and
                    # excessive-distance rejections still require correction.
                    if (rejection and rejection not in (CONTROLLED_MOTION, "action_movement_locked")
                            and current - movement.corrected_at >= 2):
                        movement.corrected_at = current
                        details = {}
                        if rejection == 'excessive_distance':
                            details['movement_details'] = dict(movement.last_rejection_details or {},
                                active_skill_cid=getattr(starter, '_active_skill_cid', None),
                                skill_task_cid=getattr(starter, '_skill_task_cid', None))
                        event("movement_rejected", connection_id=connection_id,
                              character_id=selected_character["id"], reason=rejection, **details)
                        await warp.request(selected_world)
                        warp_moves = 0
                    movement.flush(session_characters, force=stopped)
                    if current - movement.logged_at >= 2:
                        movement.logged_at = current
                        event("movement_summary", connection_id=connection_id,
                              character_id=selected_character["id"], accepted=movement.accepted,
                              rejected=movement.rejected, controlled_reports=movement.controlled_reports,
                              map_id=selected_world["map_id"],
                              position=[selected_world[k] for k in ("x", "y", "z")],
                              rotation=list(move.rotation), velocity=list(move.velocity),
                              speed=move.speed, physics=move.physics, movement_state=move.state)
                elif opcode == 610:
                    require(state in ("loading_world", "in_world"))
                    decode_sprint_request(body)
                    await send(writer, encode_sprint_start(state == "in_world" and not warp.pending and (starter is None or
                               not getattr(starter, 'arena_admission_pending', False) and starter.sprint_allowed())),
                               "SC_SPRINT_START_ACK", "world", world_key)
                elif opcode == 490:
                    require(state in ("loading_world", "in_world"))
                    decode_sprint_request(body)
                    # Client already leaves sprint locally. The recovered
                    # CS_SPRINT_END_REP does not require an acknowledgement.
                elif opcode == 889:
                    require(state == "in_world" and len(body) == 4)
                    if await warp.acknowledge(body):
                        if starter is not None:
                            await starter.enter()
                        transfer_complete.set()
                        event('world_warp_completed', character_id=selected_character['id'],
                              generation=warp.generation, ignored_moves=warp_moves)
                    else:
                        # Retain the existing initial-load compatibility ACK.
                        # An unsolicited/repeated889 does not complete a transfer.
                        await send(writer, encode_warp_finished(), 'SC_NOTIFY_WARP_FINISHED_ACK', 'world', world_key)
                elif opcode in ENVIRONMENT_UPDATES:
                    require(state in ('loading_world', 'in_world') and selected_character is not None)
                    update = decode_environment_update(body)
                    initializing = state == 'loading_world'
                    outcome = starter_content.player_settings.apply(account_id, selected_character['id'], update,
                                                                    initializing=initializing)
                    settings_event = ('player_settings_initialized' if initializing and outcome['changed']
                                      else 'player_settings_startup_preserved' if outcome['preserved_fields']
                                      else 'player_settings_saved' if outcome['changed']
                                      else 'player_settings_unchanged')
                    event(settings_event, character_id=selected_character['id'], opcode=opcode,
                          pair_count=len(update.pairs), initializing=initializing,
                          changed=outcome['changed'], preserved_fields=outcome['preserved_fields'],
                          string_length=len(update.text) if update.text is not None else None)
                elif opcode == 738:
                    require(state in ("loading_world", "in_world"))
                    decode_environment_request(body)
                    await send(writer, encode_environment_ack(starter.npc_cids if starter else (),
                        trap_cids=starter.trap_cids if starter else ()),
                               "SC_SURROUNDING_WORLD_ENVIRONMENT_ACK", "world", world_key)
                elif opcode == 233:
                    require(state in ("lobby", "loading_world", "in_world"))
                    ping = Reader(body)
                    ping.int32()
                    ping.uint64()  # InKnownServerTime
                    ping.uint64()  # InRTTEstimation
                    client_time = ping.uint64()
                    ping.finish()
                    event("ping_received")
                    await send(writer, encode_ping_ack(int(time.monotonic() * 1000), client_time),
                               "SC_PING_ACK", "world", world_key)
                elif opcode == 846:
                    require(state in ('lobby', 'loading_world', 'in_world'))
                    decode_restart_request(body)
                    # A pending transfer has another owner using these world
                    # references. Do not repurpose its connection for lobby.
                    require(not warp.pending and (starter is None or not (
                        starter.world_warp_pending
                        or getattr(starter, 'arena_admission_pending', False))))
                    restarted_id = selected_character['id'] if selected_character else None
                    if not await cleanup_character():
                        raise ValueError('Character restart cleanup failed')
                    starter = selected_character = selected_world = movement = None
                    preferred_character = None
                    state = 'lobby'
                    has_restarted = True
                    loading_moves = warp_moves = 0
                    warp = WorldWarp(warp_send, args.connection_timeout)
                    transfer_complete.set()
                    # Exact native success sends CS309 after the local restart.
                    # Keep this authenticated account/World connection in lobby.
                    await send(writer, encode_restart_ack(), 'SC_RESTART_ACK', 'world', world_key)
                    event('character_restart_ack_sent', character_id=restarted_id,
                          connection_id=connection_id)
                elif opcode == 521:
                    require(state in ("loading_world", "in_world"))
                    decode_client_exit(body)
                    event("client_exit_received", character_id=(selected_character["id"]
                                                                  if selected_character else None),
                          connection_id=connection_id)
                elif opcode == 685:
                    require(state in ("loading_world", "in_world"))
                    decode_logoff_request(body)
                    logoff_requested = True
                    event("world_logoff_requested",
                          character_id=(selected_character["id"] if selected_character else None),
                          connection_id=connection_id)
                    break
                else:
                    if starter is not None and (getattr(starter, 'world_warp_pending', False)
                            or getattr(starter, 'arena_admission_pending', False)):
                        event('gameplay_during_warp_ignored', character_id=selected_character['id'],
                              opcode=opcode, generation=warp.generation)
                        continue
                    if (starter is not None and state == 'in_world'
                            and starter_content.arena_protocol.handles(body)
                            and await starter_content.arena_protocol.handle(starter, body)):
                        continue
                    if starter is not None and (state == "in_world" or state == "loading_world" and opcode == 6) and await starter.handle(body):
                        continue
                    event("unsupported_world_opcode", opcode=opcode)
        except asyncio.IncompleteReadError as error:
            event("world_closed", incomplete_field_bytes=len(error.partial))
        except asyncio.TimeoutError:
            event("world_waiting_for_protocol", warp_pending=warp.pending,
                  warp_phase=warp.phase, warp_generation=warp.generation)
        except Exception as error:
            event("world_error", error_type=type(error).__name__, stage=selection_stage,
                  traceback=safe_traceback(error))
        finally:
            cleanup_ok = False
            try:
                cleanup_ok = await cleanup_character()
            finally:
                if account_id is not None and account_world_owners.is_owner(account_id, writer):
                    if cleanup_ok:
                        account_world_owners.release(account_id, writer)
                        event("account_session_released", account_id=account_id,
                              connection_id=connection_id)
                    else:
                        event("account_session_retained", account_id=account_id,
                              connection_id=connection_id, reason="cleanup_incomplete")
                if logoff_requested and cleanup_ok:
                    try:
                        await send(writer, encode_logoff_ack(), "SC_LOGOFF_ACK", "world", world_key)
                    except Exception as error:
                        event("world_logoff_ack_error", connection_id=connection_id,
                              error_type=type(error).__name__)
                elif logoff_requested:
                    event("world_logoff_ack_suppressed", connection_id=connection_id,
                          reason="cleanup_incomplete")
                await close_connection(writer)
                handlers.discard(asyncio.current_task())
                event("world_disconnected", connection_id=connection_id, state=state)

    auth_server = await asyncio.start_server(auth, "127.0.0.1", args.auth_port)
    world_server = None
    panel = None
    gateway = None
    try:
        world_server = await asyncio.start_server(world, "127.0.0.1", args.world_port)
        launcher_config = getattr(args, "launcher_config", None)
        if launcher_config is not None:
            from launcher_gateway import LauncherGateway
            gateway = LauncherGateway(launcher_config, accounts, auth, world)
            await gateway.start()
        panel = await start_admin_panel(starter_content, characters, accounts, reservations, event,
                                        args.ready_file.parent)
        result["status"] = "listening"
        save(args.result_file, result)
        ready = {"ready": True, "pid": os.getpid(), "bind": result["bind"], "utc": now()}
        if gateway is not None:
            ready["launcher_gateway"] = f"127.0.0.1:{gateway.port}"
        if launch_profiles is not None and process_launches is not None:
            ready["operator_launch"] = {
                "profile_file": str(Path(profile_file).resolve()),
                "directory": str(Path(process_directory).resolve()),
                "executable": str(Path(args.client_executable).resolve()),
                "character_launch": True,
            }
        save(args.ready_file, ready)
        event("server_started", supported_character_profiles=len(characters.profiles),
              character_slots=characters.slot_count)
        while args.stop_file is None or not args.stop_file.exists():
            await asyncio.sleep(0.5)
            for ticket in tuple(tickets):
                if tickets[ticket][0] <= time.monotonic():
                    del tickets[ticket]
            # Expiry and commands share publication ordering. Keep at most one
            # maintenance task; a slow peer must not stall the stop-file loop.
            if party_maintenance_task is None or party_maintenance_task.done():
                party_maintenance_task = asyncio.create_task(maintain_parties())
                handlers.add(party_maintenance_task)
                party_maintenance_task.add_done_callback(handlers.discard)
            scopes = set(starter_content.arenas.active_worlds())
            for scope, task in tuple(arena_clock_tasks.items()):
                if scope not in scopes and task.done():
                    del arena_clock_tasks[scope]
            for scope in scopes:
                if scope.match_id in starter_content.arena_protocol.transitions:
                    continue
                task = arena_clock_tasks.get(scope)
                if task is not None and not task.done():
                    continue
                task = asyncio.create_task(scope.advance_clock())
                arena_clock_tasks[scope] = task
                handlers.add(task)
                def clock_finished(done, scope=scope):
                    handlers.discard(done)
                    if not done.cancelled() and done.exception() is not None:
                        error = done.exception()
                        signature = type(error), str(error)
                        if getattr(scope, '_last_clock_error', None) != signature:
                            scope._last_clock_error = signature
                            event('arena_clock_error', match_id=scope.match_id, error_type=type(error).__name__)
                    else:
                        scope._last_clock_error = None
                task.add_done_callback(clock_finished)
    finally:
        result["status"] = "stopping"
        save(args.ready_file, {"ready": False, "pid": os.getpid(), "utc": now()})
        if panel is not None:
            await panel.close()
        if gateway is not None:
            await gateway.close()
        auth_server.close()
        if world_server is not None:
            world_server.close()
        closing_handlers = tuple(handlers)
        for task in closing_handlers:
            task.cancel()
        for writer in tuple(connections):
            writer.close()
        await asyncio.gather(*closing_handlers, return_exceptions=True)
        bots = getattr(starter_content, 'bot_scenarios', None)
        if bots is not None:
            await bots.close()
        await starter_content.party_protocol.close()
        await starter_content.arena_protocol.close()
        await starter_content.world_players.close()
        await starter_content.visibility.close()
        await starter_content.world_npcs.close()
        starter_content.geometry.close()
        # Python 3.13 Server.wait_closed also waits for its connections.
        # Close them first so an idle client cannot deadlock shutdown.
        await auth_server.wait_closed()
        if world_server is not None:
            await world_server.wait_closed()
        tickets.clear()
        result["status"] = "stopped"
        result["finished_utc"] = now()
        event("server_stopped")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key-file", type=Path, required=True)
    parser.add_argument("--auth-port", type=int, default=9993)
    parser.add_argument("--world-port", type=int, default=9994)
    parser.add_argument("--backup-root", type=Path, default=DEFAULT_BACKUP_ROOT)
    parser.add_argument('--launch-profile-file', type=Path)
    parser.add_argument('--launch-process-directory', type=Path)
    parser.add_argument('--client-executable', type=Path)
    parser.add_argument('--launcher-config', type=Path)
    parser.add_argument("--result-file", type=Path, required=True)
    parser.add_argument("--ready-file", type=Path, required=True)
    parser.add_argument("--stop-file", type=Path, help="Request graceful shutdown by creating this file")
    parser.add_argument("--connection-timeout", type=int, default=600)
    parser.add_argument("--world-version-delay", type=float, default=0.0)
    parser.add_argument("--character-list-delay", type=float, default=0.0)
    args = parser.parse_args()
    if (not 1 <= args.auth_port <= 65535 or not 1 <= args.world_port <= 65535
            or args.auth_port == args.world_port):
        parser.error('Auth and world ports must be distinct valid TCP ports')
    if bool(args.launch_process_directory) != bool(args.client_executable) or (
            args.launch_process_directory is not None and args.launch_profile_file is None):
        parser.error('Process-bound accounts require profile file, process directory and client executable')
    if not 30 <= args.connection_timeout <= 1800:
        parser.error("Timeout must be between 30 and 1800 seconds")
    try:
        asyncio.run(run(args))
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
