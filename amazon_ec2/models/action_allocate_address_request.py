from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.domain import DomainOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionAllocateAddressRequest(SdkBaseModel):
    action: Literal["AllocateAddress"] = Field(default="AllocateAddress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    domain: Optional[DomainOrStr] = Field(default=UNSET, alias="Domain")
    """The network (vpc)."""

    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The Elastic IP address to recover or an IPv4 address from an address pool."""

    public_ipv4_pool: Optional[str] = Field(default=UNSET, alias="PublicIpv4Pool")
    """The ID of an address pool that you own. Use this parameter to let Amazon EC2 select an address from the address
    pool. To specify a specific address from the address pool, use the Address parameter instead."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """A unique set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP
    addresses. Use this parameter to limit the IP address to this location. IP addresses cannot move between network
    border groups."""

    customer_owned_ipv4_pool: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIpv4Pool")
    """The ID of a customer-owned address pool. Use this parameter to let Amazon EC2 select an address from the address
    pool. Alternatively, specify a specific address from the address pool."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the Elastic IP address."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The ID of an IPAM pool which has an Amazon-provided or BYOIP public IPv4 CIDR provisioned to it. For more
    information, see Allocate sequential Elastic IP addresses from an IPAM pool in the Amazon VPC IPAM User Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAllocateAddressRequestDict(TypedDict):
    action: Literal["AllocateAddress"]
    version: Literal["2016-11-15"]
    domain: NotRequired[DomainOrStr]
    address: NotRequired[str]
    public_ipv4_pool: NotRequired[str]
    network_border_group: NotRequired[str]
    customer_owned_ipv4_pool: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    ipam_pool_id: NotRequired[str]
    dry_run: NotRequired[bool]
