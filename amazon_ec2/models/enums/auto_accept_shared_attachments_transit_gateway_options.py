from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoAcceptSharedAttachmentsTransitGatewayOptions(str, Enum):
    """Indicates whether attachment requests are automatically accepted."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


AutoAcceptSharedAttachmentsTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    AutoAcceptSharedAttachmentsTransitGatewayOptions | str,
    open_enum_validator(AutoAcceptSharedAttachmentsTransitGatewayOptions),
]
