from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateSubnet(str, Enum):
    """The current state of the subnet. failed: The underlying infrastructure to support the subnet failed to provision
    as expected. failed-insufficient-capacity: The underlying infrastructure to support the subnet failed to provision
    due to a shortage of EC2 instance capacity."""

    PENDING = "pending"
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    FAILED = "failed"
    FAILED_INSUFFICIENT_CAPACITY = "failed-insufficient-capacity"

    __str__ = str.__str__


StateSubnetOrStr: TypeAlias = Annotated[StateSubnet | str, open_enum_validator(StateSubnet)]
