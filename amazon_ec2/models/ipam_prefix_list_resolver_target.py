from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_ipam_prefix_list_resolver_target_api import (
    StateAmazonElasticComputeCloudIpamPrefixListResolverTargetApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class IpamPrefixListResolverTarget(SdkBaseModel):
    ipam_prefix_list_resolver_target_id: Optional[str] = Field(default=UNSET, alias="IpamPrefixListResolverTargetId")
    """The ID of the IPAM prefix list resolver target."""

    ipam_prefix_list_resolver_target_arn: Optional[str] = Field(default=UNSET, alias="IpamPrefixListResolverTargetArn")
    """The Amazon Resource Name (ARN) of the IPAM prefix list resolver target."""

    ipam_prefix_list_resolver_id: Optional[str] = Field(default=UNSET, alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver associated with this target."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the IPAM prefix list resolver target."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the managed prefix list associated with this target."""

    prefix_list_region: Optional[str] = Field(default=UNSET, alias="PrefixListRegion")
    """The Amazon Web Services Region where the prefix list associated with this target is located."""

    desired_version: Optional[int] = Field(default=UNSET, alias="DesiredVersion")
    """The desired version of the prefix list that this target should synchronize with."""

    last_synced_version: Optional[int] = Field(default=UNSET, alias="LastSyncedVersion")
    """The version of the prefix list that was last successfully synchronized by this target."""

    track_latest_version: Optional[bool] = Field(default=UNSET, alias="TrackLatestVersion")
    """Indicates whether this target automatically tracks the latest version of the prefix list."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A message describing the current state of the IPAM prefix list resolver target, including any error
    information."""

    state: Optional[StateAmazonElasticComputeCloudIpamPrefixListResolverTargetApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The current state of the IPAM prefix list resolver target. Valid values include create-in-progress,
    create-complete, create-failed, modify-in-progress, modify-complete, modify-failed, delete-in-progress,
    delete-complete, and delete-failed."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the IPAM prefix list resolver target."""


class IpamPrefixListResolverTargetDict(TypedDict):
    ipam_prefix_list_resolver_target_id: NotRequired[str]
    ipam_prefix_list_resolver_target_arn: NotRequired[str]
    ipam_prefix_list_resolver_id: NotRequired[str]
    owner_id: NotRequired[str]
    prefix_list_id: NotRequired[str]
    prefix_list_region: NotRequired[str]
    desired_version: NotRequired[int]
    last_synced_version: NotRequired[int]
    track_latest_version: NotRequired[bool]
    state_message: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudIpamPrefixListResolverTargetApiOrStr]
    tags: NotRequired[list[TagModelDict]]
