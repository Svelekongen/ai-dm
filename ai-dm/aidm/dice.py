# aidm/dice.py
import random
import re

_dice_re = re.compile(r"(?P<num>\d+)d(?P<sides>\d+)(?P<mod>(kh|kl)\d+)?(?P<tail>.*)")


def roll_notation(notation: str, rng: random.Random) -> dict:
    """
    Støtte: XdY, +/-, kh/kl, flat mod. Eksempler: "1d20+5", "2d20kh1+7", "2d6+3"
    Returnerer {"total": int, "detail": "…"}
    """
    expr = notation.replace(" ", "")
    # håndter advantage/ disadvantage som syntaks: "1d20+7 adv" -> "2d20kh1+7"
    expr = expr.replace(" adv", "").replace(" disadv", "")
    # enkel path: 2d20kh1 etc.
    m = _dice_re.match(expr)
    if not m:
        # fallback: bare eval av +/-, men uten farlig eval
        return {"total": int(expr), "detail": expr}

    num = int(m.group("num"))
    sides = int(m.group("sides"))
    mod = m.group("mod") or ""
    tail = m.group("tail") or ""

    rolls = [rng.randint(1, sides) for _ in range(num)]
    kept = rolls
    if mod.startswith("kh"):
        k = int(mod[2:])
        kept = sorted(rolls, reverse=True)[:k]
    elif mod.startswith("kl"):
        k = int(mod[2:])
        kept = sorted(rolls)[:k]

    subtotal = sum(kept)

    # tail kan inneholde +5, -1 osv.
    flat = 0
    if tail:
        # veldig enkel parser for +/-
        for part in re.findall(r"[+-]\d+", tail):
            flat += int(part)

    total = subtotal + flat
    detail = f"{total} ({notation} => rolls={rolls}, kept={kept}, flat={flat})"
    return {"total": total, "detail": detail}
