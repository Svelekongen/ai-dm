# aidm/models.py
from typing import Optional, Dict, Any, List
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime


class Campaign(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    setting: str = "Generic Fantasy"


class Character(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    campaign_id: int = Field(foreign_key="campaign.id")
    name: str
    sheet_json: Dict[str, Any] = Field(
        default_factory=dict, sa_column_kwargs={"type_": "JSON"}
    )
    hp_current: int = 1
    hp_max: int = 1
    ac: int = 10
    owner: str = "player"  # "player" | "gm" | "npc"


class Encounter(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    campaign_id: int = Field(foreign_key="campaign.id")
    name: str
    round: int = 1
    initiative_order: List[int] = Field(
        default_factory=list, sa_column_kwargs={"type_": "JSON"}
    )
    active_index: int = 0


class Roll(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    encounter_id: int = Field(foreign_key="encounter.id")
    actor_id: Optional[int] = None
    target_id: Optional[int] = None
    notation: str
    outcome: str  # f.eks. "18 (1d20+5=13+5)"
    tags: List[str] = Field(default_factory=list, sa_column_kwargs={"type_": "JSON"})
    ts: datetime = Field(default_factory=datetime.utcnow)


class Turn(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    encounter_id: int = Field(foreign_key="encounter.id")
    actor_id: int
    action_json: Dict[str, Any] = Field(
        default_factory=dict, sa_column_kwargs={"type_": "JSON"}
    )
    result_json: Dict[str, Any] = Field(
        default_factory=dict, sa_column_kwargs={"type_": "JSON"}
    )
    narration: str = ""
    ts: datetime = Field(default_factory=datetime.utcnow)
