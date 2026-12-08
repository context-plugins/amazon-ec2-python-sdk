from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupport(str, Enum):
    """The state of NAT gateway support for the attachment. Only the owner of the transit gateway receives this
    parameter."""

    ENABLED = "enabled"
    DISABLED = "disabled"
    ENABLING = "enabling"
    DISABLING = "disabling"

    __str__ = str.__str__


NatGatewaySupportOrStr: TypeAlias = Annotated[NatGatewaySupport | str, open_enum_validator(NatGatewaySupport)]
