from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_tenancy_variant_vharjs import InstanceTenancyVariantVharjsOrStr
from .enums.instance_type_variant_nxayrn import InstanceTypeVariantNxayrnOrStr
from .enums.offering_class import OfferingClassOrStr
from .enums.offering_type import OfferingTypeOrStr
from .enums.product_description import ProductDescriptionOrStr
from .filter import Filter, FilterDict


class ActionDescribeReservedInstancesOfferingsRequest(SdkBaseModel):
    action: Literal["DescribeReservedInstancesOfferings"] = Field(
        default="DescribeReservedInstancesOfferings", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which the Reserved Instance can be used. Either AvailabilityZone or AvailabilityZoneId
    can be specified, but not both."""

    include_marketplace: Optional[bool] = Field(default=UNSET, alias="IncludeMarketplace")
    """Include Reserved Instance Marketplace offerings in the response."""

    instance_type: Optional[InstanceTypeVariantNxayrnOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type that the reservation will cover (for example, m1.small). For more information, see Amazon EC2
    instance types in the Amazon EC2 User Guide."""

    max_duration: Optional[int] = Field(default=UNSET, alias="MaxDuration")
    """The maximum duration (in seconds) to filter when searching for offerings. Default: 94608000 (3 years)"""

    max_instance_count: Optional[int] = Field(default=UNSET, alias="MaxInstanceCount")
    """The maximum number of instances to filter when searching for offerings. Default: 20"""

    min_duration: Optional[int] = Field(default=UNSET, alias="MinDuration")
    """The minimum duration (in seconds) to filter when searching for offerings. Default: 2592000 (1 month)"""

    offering_class: Optional[OfferingClassOrStr] = Field(default=UNSET, alias="OfferingClass")
    """The offering class of the Reserved Instance. Can be standard or convertible."""

    product_description: Optional[ProductDescriptionOrStr] = Field(default=UNSET, alias="ProductDescription")
    """The Reserved Instance product platform description. Instances that include (Amazon VPC) in the description are
    for use with Amazon VPC."""

    reserved_instances_offering_ids: Optional[list[str]] = Field(default=UNSET, alias="ReservedInstancesOfferingIds")
    """One or more Reserved Instances offering IDs."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone. Either AvailabilityZone or AvailabilityZoneId can be specified, but not both."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. availability-zone - The Availability Zone where the Reserved Instance can be used.
    availability-zone-id - The ID of the Availability Zone where the Reserved Instance can be used. duration - The
    duration of the Reserved Instance (for example, one year or three years), in seconds (31536000 | 94608000).
    fixed-price - The purchase price of the Reserved Instance (for example, 9800.0). instance-type - The instance type
    that is covered by the reservation. marketplace - Set to true to show only Reserved Instance Marketplace offerings.
    When this filter is not used, which is the def"""

    instance_tenancy: Optional[InstanceTenancyVariantVharjsOrStr] = Field(default=UNSET, alias="InstanceTenancy")
    """The tenancy of the instances covered by the reservation. A Reserved Instance with a tenancy of dedicated is
    applied to instances that run in a VPC on single-tenant hardware (i.e., Dedicated Instances). Important: The host
    value cannot be used with this parameter. Use the default or dedicated values only. Default: default"""

    offering_type: Optional[OfferingTypeOrStr] = Field(default=UNSET, alias="OfferingType")
    """The Reserved Instance offering type. If you are using tools that predate the 2011-11-01 API version, you only
    have access to the Medium Utilization Reserved Instance offering type."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results of the initial
    request can be seen by sending another request with the returned NextToken value. The maximum is 100. Default:
    100"""


class ActionDescribeReservedInstancesOfferingsRequestDict(TypedDict):
    action: Literal["DescribeReservedInstancesOfferings"]
    version: Literal["2016-11-15"]
    availability_zone: NotRequired[str]
    include_marketplace: NotRequired[bool]
    instance_type: NotRequired[InstanceTypeVariantNxayrnOrStr]
    max_duration: NotRequired[int]
    max_instance_count: NotRequired[int]
    min_duration: NotRequired[int]
    offering_class: NotRequired[OfferingClassOrStr]
    product_description: NotRequired[ProductDescriptionOrStr]
    reserved_instances_offering_ids: NotRequired[list[str]]
    availability_zone_id: NotRequired[str]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    instance_tenancy: NotRequired[InstanceTenancyVariantVharjsOrStr]
    offering_type: NotRequired[OfferingTypeOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
