from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusNetworkInterface(str, Enum):
    """The status of the network interface."""

    AVAILABLE = "available"
    ASSOCIATED = "associated"
    ATTACHING = "attaching"
    IN_USE = "in-use"
    DETACHING = "detaching"

    __str__ = str.__str__


StatusNetworkInterfaceOrStr: TypeAlias = Annotated[
    StatusNetworkInterface | str, open_enum_validator(StatusNetworkInterface)
]
