from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePublicIpv4PoolRequest(SdkBaseModel):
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


class DeletePublicIpv4PoolRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    pool_id: str
    network_border_group: NotRequired[str]
