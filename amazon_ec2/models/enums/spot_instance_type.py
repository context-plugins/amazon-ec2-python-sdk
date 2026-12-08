from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpotInstanceType(str, Enum):
    """The Spot Instance request type. For RunInstances, persistent Spot Instance requests are only supported when the
    instance interruption behavior is either hibernate or stop."""

    ONE_TIME = "one-time"
    PERSISTENT = "persistent"

    __str__ = str.__str__


SpotInstanceTypeOrStr: TypeAlias = Annotated[SpotInstanceType | str, open_enum_validator(SpotInstanceType)]
