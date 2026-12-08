from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAdvertiseByoipCidrRequest(SdkBaseModel):
    action: Literal["AdvertiseByoipCidr"] = Field(default="AdvertiseByoipCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr: str = Field(alias="Cidr")
    """The address range, in CIDR notation. This must be the exact range that you provisioned. You can't advertise only
    a portion of the provisioned range."""

    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The public 2-byte or 4-byte ASN that you want to advertise."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """If you have Local Zones enabled, you can choose a network border group for Local Zones when you provision and
    advertise a BYOIPv4 CIDR. Choose the network border group carefully as the EIP and the Amazon Web Services resource
    it is associated with must reside in the same network border group. You can provision BYOIP address ranges to and
    advertise them in the following Local Zone network border groups: us-east-1-dfw-2 us-west-2-lax-1 us-west-2-phx-2
    You cannot provision or advertise BYOIPv6 address ranges in Local Zones at this time."""


class ActionAdvertiseByoipCidrRequestDict(TypedDict):
    action: Literal["AdvertiseByoipCidr"]
    version: Literal["2016-11-15"]
    cidr: str
    asn: NotRequired[str]
    dry_run: NotRequired[bool]
    network_border_group: NotRequired[str]
