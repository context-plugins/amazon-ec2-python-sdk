from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteIpamPrefixListResolverRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_prefix_list_resolver_id: str = Field(alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver to delete."""


class DeleteIpamPrefixListResolverRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    ipam_prefix_list_resolver_id: str
