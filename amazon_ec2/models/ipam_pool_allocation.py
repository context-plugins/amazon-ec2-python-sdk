from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_amazon_elastic_compute_cloud_ipam_pool_allocation_api import (
    ResourceTypeAmazonElasticComputeCloudIpamPoolAllocationApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class IpamPoolAllocation(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR for the allocation. A CIDR is a representation of an IP address and its associated network mask (or
    netmask) and refers to a range of IP addresses. An IPv4 CIDR example is 10.24.34.0/23. An IPv6 CIDR example is
    2001:DB8::/32."""

    ipam_pool_allocation_id: Optional[str] = Field(default=UNSET, alias="IpamPoolAllocationId")
    """The ID of an allocation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the pool allocation."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeAmazonElasticComputeCloudIpamPoolAllocationApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The type of the resource."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The Amazon Web Services Region of the resource."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The owner of the resource."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the IPAM pool allocation."""


class IpamPoolAllocationDict(TypedDict):
    cidr: NotRequired[str]
    ipam_pool_allocation_id: NotRequired[str]
    description: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAmazonElasticComputeCloudIpamPoolAllocationApiOrStr]
    resource_region: NotRequired[str]
    resource_owner: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
