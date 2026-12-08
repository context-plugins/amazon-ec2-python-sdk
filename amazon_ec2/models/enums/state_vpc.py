from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpc(str, Enum):
    """The current state of the VPC."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"

    __str__ = str.__str__


StateVpcOrStr: TypeAlias = Annotated[StateVpc | str, open_enum_validator(StateVpc)]
