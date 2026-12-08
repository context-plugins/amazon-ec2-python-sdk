from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionProvisionPublicIpv4PoolCidrRequest(SdkBaseModel):
    action: Literal["ProvisionPublicIpv4PoolCidr"] = Field(default="ProvisionPublicIpv4PoolCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the IPAM pool you would like to use to allocate this CIDR."""

    pool_id: str = Field(alias="PoolId")
    """The ID of the public IPv4 pool you would like to use for this CIDR."""

    netmask_length: int = Field(alias="NetmaskLength")
    """The netmask length of the CIDR you would like to allocate to the public IPv4 pool. The least specific netmask
    length you can define is 24."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is
    assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see Local
    Zone availability in the Amazon EC2 User Guide."""


class ActionProvisionPublicIpv4PoolCidrRequestDict(TypedDict):
    action: Literal["ProvisionPublicIpv4PoolCidr"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    pool_id: str
    netmask_length: int
    network_border_group: NotRequired[str]
