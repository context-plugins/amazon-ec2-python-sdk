from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeAvailabilityZonesRequest(SdkBaseModel):
    action: Literal["DescribeAvailabilityZones"] = Field(default="DescribeAvailabilityZones", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    zone_names: Optional[list[str]] = Field(default=UNSET, alias="ZoneNames")
    """The names of the Availability Zones, Local Zones, and Wavelength Zones."""

    zone_ids: Optional[list[str]] = Field(default=UNSET, alias="ZoneIds")
    """The IDs of the Availability Zones, Local Zones, and Wavelength Zones."""

    all_availability_zones: Optional[bool] = Field(default=UNSET, alias="AllAvailabilityZones")
    """Include all Availability Zones, Local Zones, and Wavelength Zones regardless of your opt-in status. If you do not
    use this parameter, the results include only the zones for the Regions where you have chosen the option to opt
    in."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. group-long-name - The long name of the zone group for the Availability Zone (for example, US West
    (Oregon) 1), the Local Zone (for example, for Zone group us-west-2-lax-1, it is US West (Los Angeles), or the
    Wavelength Zone (for example, for Zone group us-east-1-wl1, it is US East (Verizon). group-name - The name of the
    zone group for the Availability Zone (for example, us-east-1-zg-1), the Local Zone (for example, us-west-2-lax-1),
    or the Wavelength Zone (for example, us-east-1-wl1). message - The Zone message. opt-in-status - The opt-in status
    (opted-in | not-opted-in | opt-in-n"""


class ActionDescribeAvailabilityZonesRequestDict(TypedDict):
    action: Literal["DescribeAvailabilityZones"]
    version: Literal["2016-11-15"]
    zone_names: NotRequired[list[str]]
    zone_ids: NotRequired[list[str]]
    all_availability_zones: NotRequired[bool]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
