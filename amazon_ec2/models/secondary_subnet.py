from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.secondary_network_type import SecondaryNetworkTypeOrStr
from .enums.state_secondary_subnet import StateSecondarySubnetOrStr
from .secondary_subnet_ipv4_cidr_block_association import (
    SecondarySubnetIpv4CidrBlockAssociation,
    SecondarySubnetIpv4CidrBlockAssociationDict,
)
from .tag_model import TagModel, TagModelDict


class SecondarySubnet(SdkBaseModel):
    secondary_subnet_id: Optional[str] = Field(default=UNSET, alias="SecondarySubnetId")
    """The ID of the secondary subnet."""

    secondary_subnet_arn: Optional[str] = Field(default=UNSET, alias="SecondarySubnetArn")
    """The Amazon Resource Name (ARN) of the secondary subnet."""

    secondary_network_id: Optional[str] = Field(default=UNSET, alias="SecondaryNetworkId")
    """The ID of the secondary network."""

    secondary_network_type: Optional[SecondaryNetworkTypeOrStr] = Field(default=UNSET, alias="SecondaryNetworkType")
    """The type of the secondary network."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the secondary subnet."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone of the secondary subnet."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the secondary subnet."""

    ipv4_cidr_block_associations: Optional[list[SecondarySubnetIpv4CidrBlockAssociation]] = Field(
        default=UNSET, alias="Ipv4CidrBlockAssociations"
    )
    """Information about the IPv4 CIDR blocks associated with the secondary subnet."""

    state: Optional[StateSecondarySubnetOrStr] = Field(default=UNSET, alias="State")
    """The state of the secondary subnet."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason for the current state of the secondary subnet."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the secondary subnet."""


class SecondarySubnetDict(TypedDict):
    secondary_subnet_id: NotRequired[str]
    secondary_subnet_arn: NotRequired[str]
    secondary_network_id: NotRequired[str]
    secondary_network_type: NotRequired[SecondaryNetworkTypeOrStr]
    owner_id: NotRequired[str]
    availability_zone_id: NotRequired[str]
    availability_zone: NotRequired[str]
    ipv4_cidr_block_associations: NotRequired[list[SecondarySubnetIpv4CidrBlockAssociationDict]]
    state: NotRequired[StateSecondarySubnetOrStr]
    state_reason: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
