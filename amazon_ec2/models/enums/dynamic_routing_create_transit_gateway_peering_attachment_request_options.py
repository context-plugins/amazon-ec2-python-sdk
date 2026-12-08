from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DynamicRoutingCreateTransitGatewayPeeringAttachmentRequestOptions(str, Enum):
    """Indicates whether dynamic routing is enabled or disabled."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DynamicRoutingCreateTransitGatewayPeeringAttachmentRequestOptionsOrStr: TypeAlias = Annotated[
    DynamicRoutingCreateTransitGatewayPeeringAttachmentRequestOptions | str,
    open_enum_validator(DynamicRoutingCreateTransitGatewayPeeringAttachmentRequestOptions),
]
