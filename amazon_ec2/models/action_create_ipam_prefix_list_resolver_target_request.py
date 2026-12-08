from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateIpamPrefixListResolverTargetRequest(SdkBaseModel):
    action: Literal["CreateIpamPrefixListResolverTarget"] = Field(
        default="CreateIpamPrefixListResolverTarget", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_prefix_list_resolver_id: str = Field(alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver that will manage the synchronization of CIDRs to the target prefix
    list."""

    prefix_list_id: str = Field(alias="PrefixListId")
    """The ID of the managed prefix list that will be synchronized with CIDRs selected by the IPAM prefix list resolver.
    This prefix list becomes an IPAM managed prefix list. An IPAM-managed prefix list is a customer-managed prefix list
    that has been associated with an IPAM prefix list resolver target. When a prefix list becomes IPAM managed, its
    CIDRs are automatically synchronized based on the IPAM prefix list resolver's CIDR selection rules, and direct CIDR
    modifications are restricted."""

    prefix_list_region: str = Field(alias="PrefixListRegion")
    """The Amazon Web Services Region where the prefix list is located. This is required when referencing a prefix list
    in a different Region."""

    desired_version: Optional[int] = Field(default=UNSET, alias="DesiredVersion")
    """The specific version of the prefix list to target. If not specified, the resolver will target the latest
    version."""

    track_latest_version: bool = Field(alias="TrackLatestVersion")
    """Indicates whether the resolver target should automatically track the latest version of the prefix list. When
    enabled, the target will always synchronize with the most current version of the prefix list. Choose this for
    automatic updates when you want your prefix lists to stay current with infrastructure changes without manual
    intervention."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the IPAM prefix list resolver target during creation. Tags help you organize and manage your
    Amazon Web Services resources."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""


class ActionCreateIpamPrefixListResolverTargetRequestDict(TypedDict):
    action: Literal["CreateIpamPrefixListResolverTarget"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_prefix_list_resolver_id: str
    prefix_list_id: str
    prefix_list_region: str
    desired_version: NotRequired[int]
    track_latest_version: bool
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
