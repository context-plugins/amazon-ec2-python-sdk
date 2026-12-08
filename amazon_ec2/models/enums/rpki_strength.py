from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RpkiStrength(str, Enum):
    """The RPKI enforcement strength for the route. Possible values: strict - Invalid routes are rejected. permissive -
    Invalid routes are accepted but flagged."""

    STRICT = "strict"
    PERMISSIVE = "permissive"

    __str__ = str.__str__


RpkiStrengthOrStr: TypeAlias = Annotated[RpkiStrength | str, open_enum_validator(RpkiStrength)]
