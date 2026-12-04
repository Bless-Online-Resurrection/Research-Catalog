"""Mana Shield source bindings and the owner's provisional 1 MP : 1 damage."""
import time
from combat_parameters import modified_parameter

STATES = {522370: "Mage_Activeskill_25", 550050: "Mage_Activeskill_25_n5",
          550051: "Mage_Activeskill_25_n5", 550052: "Mage_Activeskill_25_n5"}
SWITCHING_CIDS = frozenset((550050, 550051, 550052))
SOURCES = frozenset(-cid for cid in STATES)
STATE_NAMES = frozenset(STATES.values())
BURST_CID, BURST_STATE = 550053, "Mage_Activeskill_25_n5_1"


def active_state(target, *, now=None):
    if target.class_name != "mage" or target.dead:
        return None
    now = time.monotonic() if now is None else now
    return next((state for state in target.statuses.active.values()
        if state.caster == target.actor_sid and state.target == target.actor_sid
        and state.source in SOURCES and state.definition.name in STATE_NAMES and state.deadline > now), None)


def switching_cid(target):
    state = active_state(target)
    if state is not None and -state.source in SWITCHING_CIDS:
        return -state.source
    return None


def preview(target, damage, *, reserved_mp=0):
    state = active_state(target)
    if state is None or damage <= 0:
        return damage, 0
    available = max(0, target.mp - reserved_mp)
    # SkillChange525010: top replacement absorbs20% more per MP.
    numerator, denominator = (6, 5) if state.source == -550051 else (1, 1)
    absorbed = min(damage, available * numerator // denominator)
    cost = (absorbed * denominator + numerator - 1) // numerator
    return damage - absorbed, cost


def reflected_damage(target, damage):
    """The burst replacement also reduces reflected damage received."""
    if target.class_name != "mage":
        return damage
    now = time.monotonic()
    modifiers = tuple((kind, value) for state in target.statuses.active.values()
        if state.target == target.actor_sid and state.caster == target.actor_sid
        and state.source == -BURST_CID and state.definition.name == BURST_STATE and state.deadline > now
        for parameter, kind, value in state.definition.modifiers if parameter == "receive_deal_amplification")
    return max(0, round(modified_parameter(damage, modifiers))) if modifiers else damage
