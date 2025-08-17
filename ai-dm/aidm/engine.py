# aidm/engine.py
from typing import Dict, Any
from .tools import Tools
from .rules import AttackContext, resolve_attack


class Engine:
    def __init__(self, session_factory, storyteller):
        self.session_factory = session_factory
        self.tools = Tools(session_factory)
        self.storyteller = storyteller
        self.scene = {"location": "Skogbryn", "actors": []}
        self.recent_turns = []

    def add_actor(self, actor_dict):
        self.scene.setdefault("actors", []).append(actor_dict)

    def run_turn(self, actor, target):
        # 1) Be modellen foreslå handlinger (stub)
        plan = self.storyteller.propose_actions(self.scene, self.recent_turns)

        # 2) Utfør calls og regler
        outcome = {}
        hit = False
        dmg_amount = 0

        # eksemplifiser med et attack-context som henter fra actor/target
        ctx = AttackContext(
            to_hit_bonus=actor["to_hit_bonus"],
            target_ac=target["ac"],
            damage_notation=actor["damage_notation"],
        )

        def roller(notation, tags):
            return self.tools.roll(notation=notation, purpose=tags[0], encounter_id=1)

        resolved = resolve_attack(ctx, roller)
        hit = resolved["hit"]
        if hit and resolved["damage"]:
            # apply
            dmg_total = resolved["damage"]["total"]
            target["hp"] = max(0, target["hp"] - dmg_total)
            dmg_amount = dmg_total

        outcome["base_narration"] = plan["narration"]
        outcome["hit"] = hit
        outcome["damage_amount"] = dmg_amount

        # 3) Hent endelig narrasjon (stub)
        narration = self.storyteller.finalize_narration(self.scene, outcome)

        # 4) Oppdater recent_turns
        self.recent_turns.append(
            {
                "actor": actor["name"],
                "target": target["name"],
                "hit": hit,
                "damage": dmg_amount,
                "narration": narration,
            }
        )
        return narration
