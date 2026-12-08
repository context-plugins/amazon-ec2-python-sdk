from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_vpn import ResourceTypeVpnOrStr


class TransitGatewayRouteAttachment(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    resource_type: Optional[ResourceTypeVpnOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type. Note that the tgw-peering resource type has been deprecated."""


class TransitGatewayRouteAttachmentDict(TypedDict):
    resource_id: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVpnOrStr]
