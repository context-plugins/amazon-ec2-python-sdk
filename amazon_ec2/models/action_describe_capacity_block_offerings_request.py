from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActionDescribeCapacityBlockOfferingsRequest(SdkBaseModel):
    action: Literal["DescribeCapacityBlockOfferings"] = Field(default="DescribeCapacityBlockOfferings", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The type of instance for which the Capacity Block offering reserves capacity."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances for which to reserve capacity. Each Capacity Block can have up to 64 instances, and you
    can have up to 256 instances across Capacity Blocks."""

    start_date_range: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDateRange")
    """The earliest start date for the Capacity Block offering."""

    end_date_range: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateRange")
    """The latest end date for the Capacity Block offering."""

    capacity_duration_hours: int = Field(alias="CapacityDurationHours")
    """The reservation duration for the Capacity Block, in hours. You must specify the duration in 1-day increments up
    14 days, and in 7-day increments up to 182 days."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    ultraserver_type: Optional[str] = Field(default=UNSET, alias="UltraserverType")
    """The EC2 UltraServer type of the Capacity Block offerings."""

    ultraserver_count: Optional[int] = Field(default=UNSET, alias="UltraserverCount")
    """The number of EC2 UltraServers in the offerings."""

    all_availability_zones: Optional[bool] = Field(default=UNSET, alias="AllAvailabilityZones")
    """Include all Availability Zones and Local Zones, regardless of your opt-in status. If you do not use this
    parameter, the results include available offerings from all Availability Zones in the Amazon Web Services Region and
    Local Zones you are opted into."""


class ActionDescribeCapacityBlockOfferingsRequestDict(TypedDict):
    action: Literal["DescribeCapacityBlockOfferings"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_type: NotRequired[str]
    instance_count: NotRequired[int]
    start_date_range: NotRequired[RFC3339DateTime]
    end_date_range: NotRequired[RFC3339DateTime]
    capacity_duration_hours: int
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    ultraserver_type: NotRequired[str]
    ultraserver_count: NotRequired[int]
    all_availability_zones: NotRequired[bool]
