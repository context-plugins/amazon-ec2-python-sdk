from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionCancelReservedInstancesListingRequest(SdkBaseModel):
    action: Literal["CancelReservedInstancesListing"] = Field(default="CancelReservedInstancesListing", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    reserved_instances_listing_id: str = Field(alias="ReservedInstancesListingId")
    """The ID of the Reserved Instance listing."""


class ActionCancelReservedInstancesListingRequestDict(TypedDict):
    action: Literal["CancelReservedInstancesListing"]
    version: Literal["2016-11-15"]
    reserved_instances_listing_id: str
