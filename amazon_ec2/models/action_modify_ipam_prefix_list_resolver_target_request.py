from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyIpamPrefixListResolverTargetRequest(SdkBaseModel):
    action: Literal["ModifyIpamPrefixListResolverTarget"] = Field(
        default="ModifyIpamPrefixListResolverTarget", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_prefix_list_resolver_target_id: str = Field(alias="IpamPrefixListResolverTargetId")
    """The ID of the IPAM prefix list resolver target to modify."""

    desired_version: Optional[int] = Field(default=UNSET, alias="DesiredVersion")
    """The desired version of the prefix list to target. This allows you to pin the target to a specific version."""

    track_latest_version: Optional[bool] = Field(default=UNSET, alias="TrackLatestVersion")
    """Indicates whether the resolver target should automatically track the latest version of the prefix list. When
    enabled, the target will always synchronize with the most current version. Choose this for automatic updates when
    you want your prefix lists to stay current with infrastructure changes without manual intervention."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""


class ActionModifyIpamPrefixListResolverTargetRequestDict(TypedDict):
    action: Literal["ModifyIpamPrefixListResolverTarget"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_prefix_list_resolver_target_id: str
    desired_version: NotRequired[int]
    track_latest_version: NotRequired[bool]
    client_token: NotRequired[str]
