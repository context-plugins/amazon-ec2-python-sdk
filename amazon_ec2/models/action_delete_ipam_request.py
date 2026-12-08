from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteIpamRequest(SdkBaseModel):
    action: Literal["DeleteIpam"] = Field(default="DeleteIpam", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """The ID of the IPAM to delete."""

    cascade: Optional[bool] = Field(default=UNSET, alias="Cascade")
    """Enables you to quickly delete an IPAM, private scopes, pools in private scopes, and any allocations in the pools
    in private scopes. You cannot delete the IPAM with this option if there is a pool in your public scope. If you use
    this option, IPAM does the following: Deallocates any CIDRs allocated to VPC resources (such as VPCs) in pools in
    private scopes. No VPC resources are deleted as a result of enabling this option. The CIDR associated with the
    resource will no longer be allocated from an IPAM pool, but the CIDR itself will remain unchanged. Deprovisions all
    IPv4 CIDRs provisioned to IPAM"""


class ActionDeleteIpamRequestDict(TypedDict):
    action: Literal["DeleteIpam"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_id: str
    cascade: NotRequired[bool]
