from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationState(str, Enum):
    """The current state of the local gateway virtual interface."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


ConfigurationStateOrStr: TypeAlias = Annotated[ConfigurationState | str, open_enum_validator(ConfigurationState)]
