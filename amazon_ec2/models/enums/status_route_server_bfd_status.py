from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRouteServerBfdStatus(str, Enum):
    """The operational status of the BFD session."""

    UP = "up"
    DOWN = "down"

    __str__ = str.__str__


StatusRouteServerBfdStatusOrStr: TypeAlias = Annotated[
    StatusRouteServerBfdStatus | str, open_enum_validator(StatusRouteServerBfdStatus)
]
