from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelReservedInstancesListingRequest(SdkBaseModel):
    reserved_instances_listing_id: str = Field(alias="ReservedInstancesListingId")
    """The ID of the Reserved Instance listing."""


class CancelReservedInstancesListingRequestDict(TypedDict):
    reserved_instances_listing_id: str
