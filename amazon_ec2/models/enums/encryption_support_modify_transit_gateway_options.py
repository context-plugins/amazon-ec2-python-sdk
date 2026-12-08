from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionSupportModifyTransitGatewayOptions(str, Enum):
    """Enable or disable encryption support for VPC Encryption Control."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


EncryptionSupportModifyTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    EncryptionSupportModifyTransitGatewayOptions | str,
    open_enum_validator(EncryptionSupportModifyTransitGatewayOptions),
]
