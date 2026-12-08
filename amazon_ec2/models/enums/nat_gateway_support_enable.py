from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupportEnable(str, Enum):
    """Specifies whether to enable or disable NAT gateway support for the attachment. To enable NAT gateway support, the
    attachment must have at least one NAT gateway rule. You can't modify the NAT configuration while NAT gateway support
    is enabling or disabling. If you omit this parameter, the current value doesn't change."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


NatGatewaySupportEnableOrStr: TypeAlias = Annotated[
    NatGatewaySupportEnable | str, open_enum_validator(NatGatewaySupportEnable)
]
