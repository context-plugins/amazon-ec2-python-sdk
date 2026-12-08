from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances_listing import ReservedInstancesListing, ReservedInstancesListingDict


class DescribeReservedInstancesListingsResult(SdkBaseModel):
    reserved_instances_listings: Optional[list[ReservedInstancesListing]] = Field(
        default=UNSET, alias="ReservedInstancesListings"
    )
    """Information about the Reserved Instance listing."""


class DescribeReservedInstancesListingsResultDict(TypedDict):
    reserved_instances_listings: NotRequired[list[ReservedInstancesListingDict]]
