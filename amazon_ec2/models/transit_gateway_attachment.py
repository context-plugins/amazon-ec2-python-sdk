from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.nat_gateway_support import NatGatewaySupportOrStr
from .enums.resource_type_vpn import ResourceTypeVpnOrStr
from .enums.state_transit_gateway_attachment import StateTransitGatewayAttachmentOrStr
from .tag_model import TagModel, TagModelDict
from .transit_gateway_attachment_association import (
    TransitGatewayAttachmentAssociation,
    TransitGatewayAttachmentAssociationDict,
)


class TransitGatewayAttachment(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    transit_gateway_owner_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayOwnerId")
    """The ID of the Amazon Web Services account that owns the transit gateway."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The ID of the Amazon Web Services account that owns the resource."""

    resource_type: Optional[ResourceTypeVpnOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type. Note that the tgw-peering resource type has been deprecated."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    state: Optional[StateTransitGatewayAttachmentOrStr] = Field(default=UNSET, alias="State")
    """The attachment state. Note that the initiating state has been deprecated."""

    association: Optional[TransitGatewayAttachmentAssociation] = Field(default=UNSET, alias="Association")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the attachment."""

    nat_gateway_support: Optional[NatGatewaySupportOrStr] = Field(default=UNSET, alias="NatGatewaySupport")
    """The state of NAT gateway support for the attachment. Only the owner of the transit gateway receives this
    parameter."""


class TransitGatewayAttachmentDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    transit_gateway_owner_id: NotRequired[str]
    resource_owner_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVpnOrStr]
    resource_id: NotRequired[str]
    state: NotRequired[StateTransitGatewayAttachmentOrStr]
    association: NotRequired[TransitGatewayAttachmentAssociationDict]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    nat_gateway_support: NotRequired[NatGatewaySupportOrStr]
