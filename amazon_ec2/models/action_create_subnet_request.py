from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateSubnetRequest(SdkBaseModel):
    action: Literal["CreateSubnet"] = Field(default="CreateSubnet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the subnet."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone or Local Zone for the subnet. Default: Amazon Web Services selects one for you. If you
    create more than one subnet in your VPC, we do not necessarily select a different zone for each subnet. To create a
    subnet in a Local Zone, set this value to the Local Zone ID, for example us-west-2-lax-1a. For information about the
    Regions that support Local Zones, see Available Local Zones. To create a subnet in an Outpost, set this value to the
    Availability Zone for the Outpost and specify the Outpost ARN."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The AZ ID or the Local Zone ID of the subnet."""

    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 network range for the subnet, in CIDR notation. For example, 10.0.0.0/24. We modify the specified CIDR
    block to its canonical form; for example, if you specify 100.68.0.18/18, we modify it to 100.68.0.0/18. This
    parameter is not supported for an IPv6 only subnet."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 network range for the subnet, in CIDR notation. This parameter is required for an IPv6 only subnet."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost. If you specify an Outpost ARN, you must also specify the
    Availability Zone of the Outpost subnet."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    ipv6_native: Optional[bool] = Field(default=UNSET, alias="Ipv6Native")
    """Indicates whether to create an IPv6 only subnet."""

    ipv4_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv4IpamPoolId")
    """An IPv4 IPAM pool ID for the subnet."""

    ipv4_netmask_length: Optional[int] = Field(default=UNSET, alias="Ipv4NetmaskLength")
    """An IPv4 netmask length for the subnet."""

    ipv6_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv6IpamPoolId")
    """An IPv6 IPAM pool ID for the subnet."""

    ipv6_netmask_length: Optional[int] = Field(default=UNSET, alias="Ipv6NetmaskLength")
    """An IPv6 netmask length for the subnet."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateSubnetRequestDict(TypedDict):
    action: Literal["CreateSubnet"]
    version: Literal["2016-11-15"]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    cidr_block: NotRequired[str]
    ipv6_cidr_block: NotRequired[str]
    outpost_arn: NotRequired[str]
    vpc_id: str
    ipv6_native: NotRequired[bool]
    ipv4_ipam_pool_id: NotRequired[str]
    ipv4_netmask_length: NotRequired[int]
    ipv6_ipam_pool_id: NotRequired[str]
    ipv6_netmask_length: NotRequired[int]
    dry_run: NotRequired[bool]
