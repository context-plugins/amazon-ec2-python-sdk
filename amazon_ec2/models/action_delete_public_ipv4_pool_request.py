from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeletePublicIpv4PoolRequest(SdkBaseModel):
    action: Literal["DeletePublicIpv4Pool"] = Field(default="DeletePublicIpv4Pool", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    pool_id: str = Field(alias="PoolId")
    """The ID of the public IPv4 pool you want to delete."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is
    assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see Local
    Zone availability in the Amazon EC2 User Guide."""


class ActionDeletePublicIpv4PoolRequestDict(TypedDict):
    action: Literal["DeletePublicIpv4Pool"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    pool_id: str
    network_border_group: NotRequired[str]
