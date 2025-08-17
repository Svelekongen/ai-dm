# aidm/tools.py
import random
from typing import Callable, Optional, Dict, Any, List
from .dice import roll_notation
from .storage import get_session
from .models import Roll


class Tools:
    def __init__(self, session_factory: Callable, rng: Optional[random.Random] = None):
        self._session_factory = session_factory
        self.rng = rng or random.Random()

    def roll(
        self,
        *,
        notation: str,
        purpose: str,
        encounter_id: int,
        actor_id: Optional[int] = None,
        target_id: Optional[int] = None,
    ) -> Dict[str, Any]:
        res = roll_notation(notation, self.rng)
        with self._session_factory() as s:
            s.add(
                Roll(
                    encounter_id=encounter_id,
                    actor_id=actor_id,
                    target_id=target_id,
                    notation=notation,
                    outcome=res["detail"],
                    tags=[purpose],
                )
            )
            s.commit()
        return res

    def apply_damage(self, *, target, amount: int, dtype: str = "slashing"):
        target.hp_current = max(0, target.hp_current - amount)
        return {"hp_current": target.hp_current, "dtype": dtype}

    def check(
        self,
        *,
        bonus: int,
        dc: int,
        encounter_id: int,
        actor_id: int,
        skill: str,
        advantage: bool = False,
        disadvantage: bool = False,
    ):
        base = "1d20"
        if advantage and not disadvantage:
            base = "2d20kh1"
        elif disadvantage and not advantage:
            base = "2d20kl1"
        res = self.roll(
            notation=f"{base}+{bonus}",
            purpose="check",
            encounter_id=encounter_id,
            actor_id=actor_id,
        )
        return {"success": res["total"] >= dc, "roll": res, "dc": dc, "skill": skill}
