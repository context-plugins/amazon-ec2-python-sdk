from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityGroupReferencingSupportTransitGatewayOptions(str, Enum):
    """Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group
    management. This option is disabled by default."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


SecurityGroupReferencingSupportTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    SecurityGroupReferencingSupportTransitGatewayOptions | str,
    open_enum_validator(SecurityGroupReferencingSupportTransitGatewayOptions),
]
