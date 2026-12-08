from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpreadLevel(str, Enum):
    """Determines how placement groups spread instances. Host – You can use host only with Outpost placement groups.
    Rack – No usage restrictions."""

    HOST = "host"
    RACK = "rack"

    __str__ = str.__str__


SpreadLevelOrStr: TypeAlias = Annotated[SpreadLevel | str, open_enum_validator(SpreadLevel)]
