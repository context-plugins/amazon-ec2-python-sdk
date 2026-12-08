from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .association_status import AssociationStatus, AssociationStatusDict


class TargetNetwork(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The ID of the association."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC in which the target network (subnet) is located."""

    target_network_id: Optional[str] = Field(default=UNSET, alias="TargetNetworkId")
    """The ID of the subnet specified as the target network."""

    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint with which the target network is associated."""

    status: Optional[AssociationStatus] = Field(default=UNSET, alias="Status")
    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """The IDs of the security groups applied to the target network association."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zone names for the target network association, if the Client VPN endpoint uses a Transit
    Gateway."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The Availability Zone IDs for the target network association, if the Client VPN endpoint uses a Transit
    Gateway."""


class TargetNetworkDict(TypedDict):
    association_id: NotRequired[str]
    vpc_id: NotRequired[str]
    target_network_id: NotRequired[str]
    client_vpn_endpoint_id: NotRequired[str]
    status: NotRequired[AssociationStatusDict]
    security_groups: NotRequired[list[str]]
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
