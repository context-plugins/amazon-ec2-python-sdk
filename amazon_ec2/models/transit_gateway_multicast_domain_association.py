from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_transit_gateway_multicast_group import ResourceTypeTransitGatewayMulticastGroupOrStr
from .subnet_association import SubnetAssociation, SubnetAssociationDict


class TransitGatewayMulticastDomainAssociation(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeTransitGatewayMulticastGroupOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of resource, for example a VPC attachment."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The ID of the Amazon Web Services account that owns the transit gateway multicast domain association resource."""

    subnet: Optional[SubnetAssociation] = Field(default=UNSET, alias="Subnet")


class TransitGatewayMulticastDomainAssociationDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeTransitGatewayMulticastGroupOrStr]
    resource_owner_id: NotRequired[str]
    subnet: NotRequired[SubnetAssociationDict]
