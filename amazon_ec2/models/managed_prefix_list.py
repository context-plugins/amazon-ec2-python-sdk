from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_managed_prefix_list_api import (
    StateAmazonElasticComputeCloudManagedPrefixListApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class ManagedPrefixList(SdkBaseModel):
    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list."""

    address_family: Optional[str] = Field(default=UNSET, alias="AddressFamily")
    """The IP address version."""

    state: Optional[StateAmazonElasticComputeCloudManagedPrefixListApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the prefix list."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """The state message."""

    prefix_list_arn: Optional[str] = Field(default=UNSET, alias="PrefixListArn")
    """The Amazon Resource Name (ARN) for the prefix list."""

    prefix_list_name: Optional[str] = Field(default=UNSET, alias="PrefixListName")
    """The name of the prefix list."""

    max_entries: Optional[int] = Field(default=UNSET, alias="MaxEntries")
    """The maximum number of entries for the prefix list."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the prefix list."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the prefix list."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the owner of the prefix list."""

    ipam_prefix_list_resolver_target_id: Optional[str] = Field(default=UNSET, alias="IpamPrefixListResolverTargetId")
    """The ID of the IPAM prefix list resolver target associated with this managed prefix list. When set, this prefix
    list becomes an IPAM managed prefix list. An IPAM-managed prefix list is a customer-managed prefix list that has
    been associated with an IPAM prefix list resolver target. When a prefix list becomes IPAM managed, its CIDRs are
    automatically synchronized based on the IPAM prefix list resolver's CIDR selection rules, and direct CIDR
    modifications are restricted."""

    ipam_prefix_list_resolver_sync_enabled: Optional[bool] = Field(
        default=UNSET, alias="IpamPrefixListResolverSyncEnabled"
    )
    """Indicates whether synchronization with an IPAM prefix list resolver is enabled for this managed prefix list. When
    enabled, the prefix list CIDRs are automatically updated based on the resolver's CIDR selection rules."""


class ManagedPrefixListDict(TypedDict):
    prefix_list_id: NotRequired[str]
    address_family: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudManagedPrefixListApiOrStr]
    state_message: NotRequired[str]
    prefix_list_arn: NotRequired[str]
    prefix_list_name: NotRequired[str]
    max_entries: NotRequired[int]
    version: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    owner_id: NotRequired[str]
    ipam_prefix_list_resolver_target_id: NotRequired[str]
    ipam_prefix_list_resolver_sync_enabled: NotRequired[bool]
