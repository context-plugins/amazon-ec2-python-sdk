from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cidr_block import CidrBlock, CidrBlockDict
from .ipv6_cidr_block import Ipv6CidrBlock, Ipv6CidrBlockDict
from .vpc_peering_connection_options_description import (
    VpcPeeringConnectionOptionsDescription,
    VpcPeeringConnectionOptionsDescriptionDict,
)


class VpcPeeringConnectionVpcInfo(SdkBaseModel):
    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 CIDR block for the VPC."""

    ipv6_cidr_block_set: Optional[list[Ipv6CidrBlock]] = Field(default=UNSET, alias="Ipv6CidrBlockSet")
    """The IPv6 CIDR block for the VPC."""

    cidr_block_set: Optional[list[CidrBlock]] = Field(default=UNSET, alias="CidrBlockSet")
    """Information about the IPv4 CIDR blocks for the VPC."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the VPC."""

    peering_options: Optional[VpcPeeringConnectionOptionsDescription] = Field(default=UNSET, alias="PeeringOptions")
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region in which the VPC is located."""


class VpcPeeringConnectionVpcInfoDict(TypedDict):
    cidr_block: NotRequired[str]
    ipv6_cidr_block_set: NotRequired[list[Ipv6CidrBlockDict]]
    cidr_block_set: NotRequired[list[CidrBlockDict]]
    owner_id: NotRequired[str]
    peering_options: NotRequired[VpcPeeringConnectionOptionsDescriptionDict]
    vpc_id: NotRequired[str]
    region: NotRequired[str]
