from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .price_schedule_specification import PriceScheduleSpecification, PriceScheduleSpecificationDict


class CreateReservedInstancesListingRequest(SdkBaseModel):
    reserved_instances_id: str = Field(alias="ReservedInstancesId")
    """The ID of the active Standard Reserved Instance."""

    instance_count: int = Field(alias="InstanceCount")
    """The number of instances that are a part of a Reserved Instance account to be listed in the Reserved Instance
    Marketplace. This number should be less than or equal to the instance count associated with the Reserved Instance ID
    specified in this call."""

    price_schedules: list[PriceScheduleSpecification] = Field(alias="PriceSchedules")
    """A list specifying the price of the Standard Reserved Instance for each month remaining in the Reserved Instance
    term."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure idempotency of your listings. This helps avoid duplicate
    listings. For more information, see Ensuring Idempotency."""


class CreateReservedInstancesListingRequestDict(TypedDict):
    reserved_instances_id: str
    instance_count: int
    price_schedules: list[PriceScheduleSpecificationDict]
    client_token: str
