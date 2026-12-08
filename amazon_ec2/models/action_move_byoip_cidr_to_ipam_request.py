from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionMoveByoipCidrToIpamRequest(SdkBaseModel):
    action: Literal["MoveByoipCidrToIpam"] = Field(default="MoveByoipCidrToIpam", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    cidr: str = Field(alias="Cidr")
    """The BYOIP CIDR."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The IPAM pool ID."""

    ipam_pool_owner: str = Field(alias="IpamPoolOwner")
    """The Amazon Web Services account ID of the owner of the IPAM pool."""


class ActionMoveByoipCidrToIpamRequestDict(TypedDict):
    action: Literal["MoveByoipCidrToIpam"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    cidr: str
    ipam_pool_id: str
    ipam_pool_owner: str
