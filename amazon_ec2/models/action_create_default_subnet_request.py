from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateDefaultSubnetRequest(SdkBaseModel):
    action: Literal["CreateDefaultSubnet"] = Field(default="CreateDefaultSubnet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which to create the default subnet. Either AvailabilityZone or AvailabilityZoneId must
    be specified, but not both."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipv6_native: Optional[bool] = Field(default=UNSET, alias="Ipv6Native")
    """Indicates whether to create an IPv6 only subnet. If you already have a default subnet for this Availability Zone,
    you must delete it before you can create an IPv6 only subnet."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone. Either AvailabilityZone or AvailabilityZoneId must be specified, but not
    both."""


class ActionCreateDefaultSubnetRequestDict(TypedDict):
    action: Literal["CreateDefaultSubnet"]
    version: Literal["2016-11-15"]
    availability_zone: NotRequired[str]
    dry_run: NotRequired[bool]
    ipv6_native: NotRequired[bool]
    availability_zone_id: NotRequired[str]
