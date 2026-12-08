from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .request_ipam_resource_tag import RequestIpamResourceTag, RequestIpamResourceTagDict


class ActionModifyIpamPoolRequest(SdkBaseModel):
    action: Literal["ModifyIpamPool"] = Field(default="ModifyIpamPool", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the IPAM pool you want to modify."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the IPAM pool you want to modify."""

    auto_import: Optional[bool] = Field(default=UNSET, alias="AutoImport")
    """If true, IPAM will continuously look for resources within the CIDR range of this pool and automatically import
    them as allocations into your IPAM. The CIDRs that will be allocated for these resources must not already be
    allocated to other resources in order for the import to succeed. IPAM will import a CIDR regardless of its
    compliance with the pool's allocation rules, so a resource might be imported and subsequently marked as
    noncompliant. If IPAM discovers multiple CIDRs that overlap, IPAM will import the largest CIDR only. If IPAM
    discovers multiple CIDRs with matching CIDRs, IPAM will rand"""

    allocation_min_netmask_length: Optional[int] = Field(default=UNSET, alias="AllocationMinNetmaskLength")
    """The minimum netmask length required for CIDR allocations in this IPAM pool to be compliant. Possible netmask
    lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128. The minimum netmask
    length must be less than the maximum netmask length."""

    allocation_max_netmask_length: Optional[int] = Field(default=UNSET, alias="AllocationMaxNetmaskLength")
    """The maximum netmask length possible for CIDR allocations in this IPAM pool to be compliant. Possible netmask
    lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128.The maximum netmask
    length must be greater than the minimum netmask length."""

    allocation_default_netmask_length: Optional[int] = Field(default=UNSET, alias="AllocationDefaultNetmaskLength")
    """The default netmask length for allocations added to this pool. If, for example, the CIDR assigned to this pool is
    10.0.0.0/8 and you enter 16 here, new allocations will default to 10.0.0.0/16."""

    clear_allocation_default_netmask_length: Optional[bool] = Field(
        default=UNSET, alias="ClearAllocationDefaultNetmaskLength"
    )
    """Clear the default netmask length allocation rule for this pool."""

    add_allocation_resource_tags: Optional[list[RequestIpamResourceTag]] = Field(
        default=UNSET, alias="AddAllocationResourceTags"
    )
    """Add tag allocation rules to a pool. For more information about allocation rules, see Create a top-level pool in
    the Amazon VPC IPAM User Guide."""

    remove_allocation_resource_tags: Optional[list[RequestIpamResourceTag]] = Field(
        default=UNSET, alias="RemoveAllocationResourceTags"
    )
    """Remove tag allocation rules from a pool."""


class ActionModifyIpamPoolRequestDict(TypedDict):
    action: Literal["ModifyIpamPool"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    description: NotRequired[str]
    auto_import: NotRequired[bool]
    allocation_min_netmask_length: NotRequired[int]
    allocation_max_netmask_length: NotRequired[int]
    allocation_default_netmask_length: NotRequired[int]
    clear_allocation_default_netmask_length: NotRequired[bool]
    add_allocation_resource_tags: NotRequired[list[RequestIpamResourceTagDict]]
    remove_allocation_resource_tags: NotRequired[list[RequestIpamResourceTagDict]]
