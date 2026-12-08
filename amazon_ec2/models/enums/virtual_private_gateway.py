from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VirtualPrivateGateway(str, Enum):
    """The exclusion configuration for virtual private gateway resource."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


VirtualPrivateGatewayOrStr: TypeAlias = Annotated[
    VirtualPrivateGateway | str, open_enum_validator(VirtualPrivateGateway)
]
