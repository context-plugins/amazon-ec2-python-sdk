from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy_prioritized_without_lowestprice import (
    AllocationStrategyPrioritizedWithoutLowestpriceOrStr,
)
from .enums.reservation_type_amazon_elastic_compute_cloud_fleet_api import (
    ReservationTypeAmazonElasticComputeCloudFleetApiOrStr,
)
from .reserved_capacity_fallback_options import ReservedCapacityFallbackOptions, ReservedCapacityFallbackOptionsDict


class ReservedCapacityOptions(SdkBaseModel):
    allocation_strategy: Optional[AllocationStrategyPrioritizedWithoutLowestpriceOrStr] = Field(
        default=UNSET, alias="AllocationStrategy"
    )
    """The strategy that determines the order in which EC2 Fleet launches instances across the reservation types that
    you specify. The only supported value is prioritized, which launches instances in the priority order that you
    specify in your launch template overrides. If you don't specify an allocation strategy, instances are launched in a
    random order."""

    reservation_types: Optional[list[ReservationTypeAmazonElasticComputeCloudFleetApiOrStr]] = Field(
        default=UNSET, alias="ReservationTypes"
    )
    """The types of Capacity Reservations used for fulfilling the EC2 Fleet request."""

    reserved_capacity_fallback_options: Optional[ReservedCapacityFallbackOptions] = Field(
        default=UNSET, alias="ReservedCapacityFallbackOptions"
    )


class ReservedCapacityOptionsDict(TypedDict):
    allocation_strategy: NotRequired[AllocationStrategyPrioritizedWithoutLowestpriceOrStr]
    reservation_types: NotRequired[list[ReservationTypeAmazonElasticComputeCloudFleetApiOrStr]]
    reserved_capacity_fallback_options: NotRequired[ReservedCapacityFallbackOptionsDict]
