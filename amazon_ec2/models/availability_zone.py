from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone_geography import AvailabilityZoneGeography, AvailabilityZoneGeographyDict
from .availability_zone_message import AvailabilityZoneMessage, AvailabilityZoneMessageDict
from .availability_zone_sub_geography import AvailabilityZoneSubGeography, AvailabilityZoneSubGeographyDict
from .enums.opt_in_status import OptInStatusOrStr
from .enums.state_availability_zone import StateAvailabilityZoneOrStr


class AvailabilityZone(SdkBaseModel):
    opt_in_status: Optional[OptInStatusOrStr] = Field(default=UNSET, alias="OptInStatus")
    """For Availability Zones, this parameter always has the value of opt-in-not-required. For Local Zones and
    Wavelength Zones, this parameter is the opt-in status. The possible values are opted-in and not-opted-in."""

    messages: Optional[list[AvailabilityZoneMessage]] = Field(default=UNSET, alias="Messages")
    """Any messages about the Availability Zone, Local Zone, or Wavelength Zone."""

    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the Region."""

    zone_name: Optional[str] = Field(default=UNSET, alias="ZoneName")
    """The name of the Availability Zone, Local Zone, or Wavelength Zone."""

    zone_id: Optional[str] = Field(default=UNSET, alias="ZoneId")
    """The ID of the Availability Zone, Local Zone, or Wavelength Zone."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the zone group. For example: Availability Zones - us-east-1-zg-1 Local Zones - us-west-2-lax-1
    Wavelength Zones - us-east-1-wl1-bos-wlz-1"""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The name of the network border group."""

    zone_type: Optional[str] = Field(default=UNSET, alias="ZoneType")
    """The type of zone. Valid values: availability-zone | local-zone | wavelength-zone"""

    parent_zone_name: Optional[str] = Field(default=UNSET, alias="ParentZoneName")
    """The name of the zone that handles some of the Local Zone or Wavelength Zone control plane operations, such as API
    calls."""

    parent_zone_id: Optional[str] = Field(default=UNSET, alias="ParentZoneId")
    """The ID of the zone that handles some of the Local Zone or Wavelength Zone control plane operations, such as API
    calls."""

    group_long_name: Optional[str] = Field(default=UNSET, alias="GroupLongName")
    """The long name of the Availability Zone group, Local Zone group, or Wavelength Zone group."""

    geography: Optional[list[AvailabilityZoneGeography]] = Field(default=UNSET, alias="Geography")
    """The geography information for the Availability Zone or Local Zone. The geography is returned as a list."""

    sub_geography: Optional[list[AvailabilityZoneSubGeography]] = Field(default=UNSET, alias="SubGeography")
    """The sub-geography information for the Availability Zone or Local Zone. The sub-geography is returned as a
    list."""

    state: Optional[StateAvailabilityZoneOrStr] = Field(default=UNSET, alias="State")
    """The state of the Availability Zone, Local Zone, or Wavelength Zone. The possible values are available,
    unavailable, and constrained."""


class AvailabilityZoneDict(TypedDict):
    opt_in_status: NotRequired[OptInStatusOrStr]
    messages: NotRequired[list[AvailabilityZoneMessageDict]]
    region_name: NotRequired[str]
    zone_name: NotRequired[str]
    zone_id: NotRequired[str]
    group_name: NotRequired[str]
    network_border_group: NotRequired[str]
    zone_type: NotRequired[str]
    parent_zone_name: NotRequired[str]
    parent_zone_id: NotRequired[str]
    group_long_name: NotRequired[str]
    geography: NotRequired[list[AvailabilityZoneGeographyDict]]
    sub_geography: NotRequired[list[AvailabilityZoneSubGeographyDict]]
    state: NotRequired[StateAvailabilityZoneOrStr]
