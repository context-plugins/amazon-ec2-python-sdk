from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.location_type import LocationTypeOrStr
from .filter import Filter, FilterDict


class ActionDescribeInstanceTypeOfferingsRequest(SdkBaseModel):
    action: Literal["DescribeInstanceTypeOfferings"] = Field(default="DescribeInstanceTypeOfferings", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    location_type: Optional[LocationTypeOrStr] = Field(default=UNSET, alias="LocationType")
    """The location type. availability-zone - The Availability Zone. When you specify a location filter, it must be an
    Availability Zone for the current Region. availability-zone-id - The AZ ID. When you specify a location filter, it
    must be an AZ ID for the current Region. outpost - The Outpost ARN. When you specify a location filter, it must be
    an Outpost ARN for the current Region. region - The current Region. If you specify a location filter, it must match
    the current Region."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. instance-type - The instance type. For a list of
    possible values, see Instance. location - The location. For a list of possible identifiers, see Regions and
    Zones."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""


class ActionDescribeInstanceTypeOfferingsRequestDict(TypedDict):
    action: Literal["DescribeInstanceTypeOfferings"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    location_type: NotRequired[LocationTypeOrStr]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
