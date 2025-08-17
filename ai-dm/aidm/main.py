# aidm/main.py
from .storage import get_engine, get_session
from .llm import StoryTeller
from .engine import Engine


def session_factory():
    engine = get_engine("ai_dm.sqlite")

    def _session():
        return get_session(engine)

    return _session


def main():
    sessf = session_factory()
    storyteller = StoryTeller(client=None)  # plugg inn LLM senere
    eng = Engine(sessf, storyteller)

    # Demoaktører (én spiller, én goblin)
    thrain = {
        "id": 1,
        "name": "Thrain Stoutbow",
        "to_hit_bonus": 7,
        "damage_notation": "1d8+4",
        "hp": 38,
        "ac": 16,
    }
    goblin = {"id": 2, "name": "Goblin 1", "hp": 12, "ac": 15}

    eng.add_actor(thrain)
    eng.add_actor(goblin)

    print("== Runde 1 ==")
    narr = eng.run_turn(thrain, goblin)
    print(narr)
    print(f"{goblin['name']} HP: {goblin['hp']}")


if __name__ == "__main__":
    main()
