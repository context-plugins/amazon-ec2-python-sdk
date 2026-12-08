from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoAcceptSharedAttachmentsModifyTransitGatewayOptions(str, Enum):
    """Enable or disable automatic acceptance of attachment requests."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


AutoAcceptSharedAttachmentsModifyTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    AutoAcceptSharedAttachmentsModifyTransitGatewayOptions | str,
    open_enum_validator(AutoAcceptSharedAttachmentsModifyTransitGatewayOptions),
]
