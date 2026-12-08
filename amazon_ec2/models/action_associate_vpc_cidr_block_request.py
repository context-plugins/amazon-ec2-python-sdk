from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateVpcCidrBlockRequest(SdkBaseModel):
    action: Literal["AssociateVpcCidrBlock"] = Field(default="AssociateVpcCidrBlock", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """An IPv4 CIDR block to associate with the VPC."""

    ipv6_cidr_block_network_border_group: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlockNetworkBorderGroup")
    """The name of the location from which we advertise the IPV6 CIDR block. Use this parameter to limit the CIDR block
    to this location. You must set AmazonProvidedIpv6CidrBlock to true to use this parameter. You can have one IPv6 CIDR
    block association per network border group."""

    ipv6_pool: Optional[str] = Field(default=UNSET, alias="Ipv6Pool")
    """The ID of an IPv6 address pool from which to allocate the IPv6 CIDR block."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """An IPv6 CIDR block from the IPv6 address pool. You must also specify Ipv6Pool in the request. To let Amazon
    choose the IPv6 CIDR block for you, omit this parameter."""

    ipv4_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv4IpamPoolId")
    """Associate a CIDR allocated from an IPv4 IPAM pool to a VPC. For more information about Amazon VPC IP Address
    Manager (IPAM), see What is IPAM? in the Amazon VPC IPAM User Guide."""

    ipv4_netmask_length: Optional[int] = Field(default=UNSET, alias="Ipv4NetmaskLength")
    """The netmask length of the IPv4 CIDR you would like to associate from an Amazon VPC IP Address Manager (IPAM)
    pool. For more information about IPAM, see What is IPAM? in the Amazon VPC IPAM User Guide."""

    ipv6_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv6IpamPoolId")
    """Associates a CIDR allocated from an IPv6 IPAM pool to a VPC. For more information about Amazon VPC IP Address
    Manager (IPAM), see What is IPAM? in the Amazon VPC IPAM User Guide."""

    ipv6_netmask_length: Optional[int] = Field(default=UNSET, alias="Ipv6NetmaskLength")
    """The netmask length of the IPv6 CIDR you would like to associate from an Amazon VPC IP Address Manager (IPAM)
    pool. For more information about IPAM, see What is IPAM? in the Amazon VPC IPAM User Guide."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    amazon_provided_ipv6_cidr_block: Optional[bool] = Field(default=UNSET, alias="AmazonProvidedIpv6CidrBlock")
    """Requests an Amazon-provided IPv6 CIDR block with a /56 prefix length for the VPC. You cannot specify the range of
    IPv6 addresses or the size of the CIDR block."""


class ActionAssociateVpcCidrBlockRequestDict(TypedDict):
    action: Literal["AssociateVpcCidrBlock"]
    version: Literal["2016-11-15"]
    cidr_block: NotRequired[str]
    ipv6_cidr_block_network_border_group: NotRequired[str]
    ipv6_pool: NotRequired[str]
    ipv6_cidr_block: NotRequired[str]
    ipv4_ipam_pool_id: NotRequired[str]
    ipv4_netmask_length: NotRequired[int]
    ipv6_ipam_pool_id: NotRequired[str]
    ipv6_netmask_length: NotRequired[int]
    vpc_id: str
    amazon_provided_ipv6_cidr_block: NotRequired[bool]
