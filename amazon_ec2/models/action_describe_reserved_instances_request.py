from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.offering_class_variant_oinadh import OfferingClassVariantOinadhOrStr
from .enums.offering_type import OfferingTypeOrStr
from .filter import Filter, FilterDict


class ActionDescribeReservedInstancesRequest(SdkBaseModel):
    action: Literal["DescribeReservedInstances"] = Field(default="DescribeReservedInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    offering_class: Optional[OfferingClassVariantOinadhOrStr] = Field(default=UNSET, alias="OfferingClass")
    """Describes whether the Reserved Instance is Standard or Convertible."""

    reserved_instances_ids: Optional[list[str]] = Field(default=UNSET, alias="ReservedInstancesIds")
    """One or more Reserved Instance IDs. Default: Describes all your Reserved Instances, or only those otherwise
    specified."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. availability-zone - The Availability Zone where the Reserved Instance can be used.
    availability-zone-id - The ID of the Availability Zone where the Reserved Instance can be used. duration - The
    duration of the Reserved Instance (one year or three years), in seconds (31536000 | 94608000). end - The time when
    the Reserved Instance expires (for example, 2015-08-07T11:54:42.000Z). fixed-price - The purchase price of the
    Reserved Instance (for example, 9800.0). instance-type - The instance type that is covered by the reservation. scope
    - The scope of the Reserved Instance (Regi"""

    offering_type: Optional[OfferingTypeOrStr] = Field(default=UNSET, alias="OfferingType")
    """The Reserved Instance offering type. If you are using tools that predate the 2011-11-01 API version, you only
    have access to the Medium Utilization Reserved Instance offering type."""


class ActionDescribeReservedInstancesRequestDict(TypedDict):
    action: Literal["DescribeReservedInstances"]
    version: Literal["2016-11-15"]
    offering_class: NotRequired[OfferingClassVariantOinadhOrStr]
    reserved_instances_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    offering_type: NotRequired[OfferingTypeOrStr]
