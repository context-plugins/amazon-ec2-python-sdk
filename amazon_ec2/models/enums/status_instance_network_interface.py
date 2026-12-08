from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceNetworkInterface(str, Enum):
    """The status of the network interface."""

    AVAILABLE = "available"
    ASSOCIATED = "associated"
    ATTACHING = "attaching"
    IN_USE = "in-use"
    DETACHING = "detaching"

    __str__ = str.__str__


StatusInstanceNetworkInterfaceOrStr: TypeAlias = Annotated[
    StatusInstanceNetworkInterface | str, open_enum_validator(StatusInstanceNetworkInterface)
]
