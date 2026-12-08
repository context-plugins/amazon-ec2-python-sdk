from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_type import MemberTypeOrStr
from .enums.resource_type_transit_gateway_multicast_group import ResourceTypeTransitGatewayMulticastGroupOrStr
from .enums.source_type import SourceTypeOrStr


class TransitGatewayMulticastGroup(SdkBaseModel):
    group_ip_address: Optional[str] = Field(default=UNSET, alias="GroupIpAddress")
    """The IP address assigned to the transit gateway multicast group."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeTransitGatewayMulticastGroupOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of resource, for example a VPC attachment."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The ID of the Amazon Web Services account that owns the transit gateway multicast domain group resource."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the transit gateway attachment."""

    group_member: Optional[bool] = Field(default=UNSET, alias="GroupMember")
    """Indicates that the resource is a transit gateway multicast group member."""

    group_source: Optional[bool] = Field(default=UNSET, alias="GroupSource")
    """Indicates that the resource is a transit gateway multicast group member."""

    member_type: Optional[MemberTypeOrStr] = Field(default=UNSET, alias="MemberType")
    """The member type (for example, static)."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="SourceType")
    """The source type."""


class TransitGatewayMulticastGroupDict(TypedDict):
    group_ip_address: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    subnet_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeTransitGatewayMulticastGroupOrStr]
    resource_owner_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    group_member: NotRequired[bool]
    group_source: NotRequired[bool]
    member_type: NotRequired[MemberTypeOrStr]
    source_type: NotRequired[SourceTypeOrStr]
