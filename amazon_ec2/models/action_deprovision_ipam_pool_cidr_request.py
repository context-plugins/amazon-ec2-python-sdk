from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeprovisionIpamPoolCidrRequest(SdkBaseModel):
    action: Literal["DeprovisionIpamPoolCidr"] = Field(default="DeprovisionIpamPoolCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the pool that has the CIDR you want to deprovision."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR which you want to deprovision from the pool."""


class ActionDeprovisionIpamPoolCidrRequestDict(TypedDict):
    action: Literal["DeprovisionIpamPoolCidr"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    cidr: NotRequired[str]
