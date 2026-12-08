from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeReservedInstancesListingsRequest(SdkBaseModel):
    action: Literal["DescribeReservedInstancesListings"] = Field(
        default="DescribeReservedInstancesListings", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesId")
    """One or more Reserved Instance IDs."""

    reserved_instances_listing_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesListingId")
    """One or more Reserved Instance listing IDs."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. reserved-instances-id - The ID of the Reserved Instances. reserved-instances-listing-id -
    The ID of the Reserved Instances listing. status - The status of the Reserved Instance listing (pending | active |
    cancelled | closed). status-message - The reason for the status."""


class ActionDescribeReservedInstancesListingsRequestDict(TypedDict):
    action: Literal["DescribeReservedInstancesListings"]
    version: Literal["2016-11-15"]
    reserved_instances_id: NotRequired[str]
    reserved_instances_listing_id: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
