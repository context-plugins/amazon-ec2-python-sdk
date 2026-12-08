from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupportVariantNycemj(str, Enum):
    """The state of NAT gateway support for the attachment."""

    ENABLED = "enabled"
    DISABLED = "disabled"
    ENABLING = "enabling"
    DISABLING = "disabling"

    __str__ = str.__str__


NatGatewaySupportVariantNycemjOrStr: TypeAlias = Annotated[
    NatGatewaySupportVariantNycemj | str, open_enum_validator(NatGatewaySupportVariantNycemj)
]
