from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_type_variant_bbizvl import InstanceTypeVariantBbizvlOrStr
from .filter import Filter, FilterDict


class ActionDescribeSpotPriceHistoryRequest(SdkBaseModel):
    action: Literal["DescribeSpotPriceHistory"] = Field(default="DescribeSpotPriceHistory", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """Filters the results by the specified ID of the Availability Zone. Either AvailabilityZone or AvailabilityZoneId
    can be specified, but not both"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time, up to the past 90 days, from which to start retrieving the price history data, in UTC format
    (for example, YYYY-MM-DDTHH:MM:SSZ)."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The date and time, up to the current date, from which to stop retrieving the price history data, in UTC format
    (for example, YYYY-MM-DDTHH:MM:SSZ)."""

    instance_types: Optional[list[InstanceTypeVariantBbizvlOrStr]] = Field(default=UNSET, alias="InstanceTypes")
    """Filters the results by the specified instance types."""

    product_descriptions: Optional[list[str]] = Field(default=UNSET, alias="ProductDescriptions")
    """Filters the results by the specified basic product descriptions."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The Availability Zone for which prices should be returned. availability-zone-id
    - The ID of the Availability Zone for which prices should be returned. instance-type - The type of instance (for
    example, m3.medium). product-description - The product description for the Spot price (Linux/UNIX | Red Hat
    Enterprise Linux | SUSE Linux | Windows | Linux/UNIX (Amazon VPC) | Red Hat Enterprise Linux (Amazon VPC) | SUSE
    Linux (Amazon VPC) | Windows (Amazon VPC)). spot-price - The Spot price. The value must match exactly (or use
    wildcards; greater than or less than compar"""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """Filters the results by the specified Availability Zone. Either AvailabilityZone or AvailabilityZoneId can be
    specified, but not both"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""


class ActionDescribeSpotPriceHistoryRequestDict(TypedDict):
    action: Literal["DescribeSpotPriceHistory"]
    version: Literal["2016-11-15"]
    availability_zone_id: NotRequired[str]
    dry_run: NotRequired[bool]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    instance_types: NotRequired[list[InstanceTypeVariantBbizvlOrStr]]
    product_descriptions: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    availability_zone: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
