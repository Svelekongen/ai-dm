# aidm/llm.py
from typing import Dict, Any, List, Callable

SYSTEM_PATH = "aidm/prompts/system.txt"
DEV_PATH = "aidm/prompts/developer.txt"


def load_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def build_messages(
    scene: Dict[str, Any], recent_turns: List[Dict[str, Any]]
) -> List[Dict[str, str]]:
    system = load_text(SYSTEM_PATH)
    developer = load_text(DEV_PATH)
    return [
        {"role": "system", "content": system},
        {"role": "developer", "content": developer},
        {
            "role": "user",
            "content": f"SCENE:\n{scene}\nRECENT_TURNS:\n{recent_turns}\n\nSkriv neste DM-respons som JSON: {{intent, calls:[...], narration, await_player}}",
        },
    ]


class StoryTeller:
    def __init__(self, client):
        self.client = client  # plugg inn OpenAI-klient når du vil

    def propose_actions(self, scene, recent_turns) -> Dict[str, Any]:
        # Kall modellen her. Under har vi en stub for å komme i gang uten nett.
        # Returnér et "LLM-svar" i forventet format.
        return {
            "intent": "attack",
            "calls": [
                {"tool": "roll", "args": {"notation": "1d20+7", "purpose": "attack"}},
                {"tool": "roll", "args": {"notation": "1d8+4", "purpose": "damage"}},
            ],
            "narration": "Thrain styrter frem, battleaxen suser—",
            "await_player": True,
        }

    def finalize_narration(self, scene, actions_result) -> str:
        # Etter at tools er kjørt, send nytt kall for endelig narrasjon (stub her)
        return f"{actions_result.get('base_narration','')} Treffer? {actions_result.get('hit')} Skade: {actions_result.get('damage_amount')}"
