from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dynamic_routing import DynamicRoutingOrStr


class TransitGatewayPeeringAttachmentOptions(SdkBaseModel):
    dynamic_routing: Optional[DynamicRoutingOrStr] = Field(default=UNSET, alias="DynamicRouting")
    """Describes whether dynamic routing is enabled or disabled for the transit gateway peering attachment."""


class TransitGatewayPeeringAttachmentOptionsDict(TypedDict):
    dynamic_routing: NotRequired[DynamicRoutingOrStr]
