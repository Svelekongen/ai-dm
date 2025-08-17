# aidm/rules.py
from dataclasses import dataclass


@dataclass
class AttackContext:
    to_hit_bonus: int
    target_ac: int
    damage_notation: str


def resolve_attack(attack_ctx: AttackContext, roller) -> dict:
    atk = roller("1d20+" + str(attack_ctx.to_hit_bonus), tags=["attack"])
    hit = atk["total"] >= attack_ctx.target_ac
    dmg = None
    if hit:
        dmg = roller(attack_ctx.damage_notation, tags=["damage"])
    return {"hit": hit, "attack": atk, "damage": dmg}
