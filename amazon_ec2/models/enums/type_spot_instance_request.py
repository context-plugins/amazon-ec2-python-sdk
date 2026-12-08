from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSpotInstanceRequest(str, Enum):
    """The Spot Instance request type."""

    ONE_TIME = "one-time"
    PERSISTENT = "persistent"

    __str__ = str.__str__


TypeSpotInstanceRequestOrStr: TypeAlias = Annotated[
    TypeSpotInstanceRequest | str, open_enum_validator(TypeSpotInstanceRequest)
]
