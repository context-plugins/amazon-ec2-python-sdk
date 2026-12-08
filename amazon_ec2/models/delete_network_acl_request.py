from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNetworkAclRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_acl_id: str = Field(alias="NetworkAclId")
    """The ID of the network ACL."""


class DeleteNetworkAclRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    network_acl_id: str
