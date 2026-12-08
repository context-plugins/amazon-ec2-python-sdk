from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionAllocateIpamPoolCidrRequest(SdkBaseModel):
    action: Literal["AllocateIpamPoolCidr"] = Field(default="AllocateIpamPoolCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the IPAM pool from which you would like to allocate a CIDR."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR you would like to allocate from the IPAM pool. Note the following: If there is no DefaultNetmaskLength
    allocation rule set on the pool, you must specify either the NetmaskLength or the CIDR. If the DefaultNetmaskLength
    allocation rule is set on the pool, you can specify either the NetmaskLength or the CIDR and the
    DefaultNetmaskLength allocation rule will be ignored. Possible values: Any available IPv4 or IPv6 CIDR."""

    netmask_length: Optional[int] = Field(default=UNSET, alias="NetmaskLength")
    """The netmask length of the CIDR you would like to allocate from the IPAM pool. Note the following: If there is no
    DefaultNetmaskLength allocation rule set on the pool, you must specify either the NetmaskLength or the CIDR. If the
    DefaultNetmaskLength allocation rule is set on the pool, you can specify either the NetmaskLength or the CIDR and
    the DefaultNetmaskLength allocation rule will be ignored. Possible netmask lengths for IPv4 addresses are 0 - 32.
    Possible netmask lengths for IPv6 addresses are 0 - 128."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the allocation."""

    preview_next_cidr: Optional[bool] = Field(default=UNSET, alias="PreviewNextCidr")
    """A preview of the next available CIDR in a pool."""

    allowed_cidrs: Optional[list[str]] = Field(default=UNSET, alias="AllowedCidrs")
    """Include a particular CIDR range that can be returned by the pool. Allowed CIDRs are only allowed if using netmask
    length for allocation."""

    disallowed_cidrs: Optional[list[str]] = Field(default=UNSET, alias="DisallowedCidrs")
    """Exclude a particular CIDR range from being returned by the pool. Disallowed CIDRs are only allowed if using
    netmask length for allocation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value. If you specify tags, the request is authorized
    against the allocation resource in addition to the pool resource."""


class ActionAllocateIpamPoolCidrRequestDict(TypedDict):
    action: Literal["AllocateIpamPoolCidr"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    cidr: NotRequired[str]
    netmask_length: NotRequired[int]
    client_token: NotRequired[str]
    description: NotRequired[str]
    preview_next_cidr: NotRequired[bool]
    allowed_cidrs: NotRequired[list[str]]
    disallowed_cidrs: NotRequired[list[str]]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
