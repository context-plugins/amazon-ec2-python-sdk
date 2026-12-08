from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances_listing import ReservedInstancesListing, ReservedInstancesListingDict


class CreateReservedInstancesListingResult(SdkBaseModel):
    reserved_instances_listings: Optional[list[ReservedInstancesListing]] = Field(
        default=UNSET, alias="ReservedInstancesListings"
    )
    """Information about the Standard Reserved Instance listing."""


class CreateReservedInstancesListingResultDict(TypedDict):
    reserved_instances_listings: NotRequired[list[ReservedInstancesListingDict]]
