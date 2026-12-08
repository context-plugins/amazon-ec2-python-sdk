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
from .fleet_capacity_reservation_target_request import (
    FleetCapacityReservationTargetRequest,
    FleetCapacityReservationTargetRequestDict,
)
from .reserved_capacity_fallback_options_request import (
    ReservedCapacityFallbackOptionsRequest,
    ReservedCapacityFallbackOptionsRequestDict,
)


class ReservedCapacityOptionsRequest(SdkBaseModel):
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
    """The types of Capacity Reservations to use for fulfilling the EC2 Fleet request. This is an ordered list: EC2
    Fleet attempts to launch instances into each Capacity Reservation type in the order that you specify them before
    moving on to the next type."""

    capacity_reservation_target: Optional[FleetCapacityReservationTargetRequest] = Field(
        default=UNSET, alias="CapacityReservationTarget"
    )
    reserved_capacity_fallback_options: Optional[ReservedCapacityFallbackOptionsRequest] = Field(
        default=UNSET, alias="ReservedCapacityFallbackOptions"
    )


class ReservedCapacityOptionsRequestDict(TypedDict):
    allocation_strategy: NotRequired[AllocationStrategyPrioritizedWithoutLowestpriceOrStr]
    reservation_types: NotRequired[list[ReservationTypeAmazonElasticComputeCloudFleetApiOrStr]]
    capacity_reservation_target: NotRequired[FleetCapacityReservationTargetRequestDict]
    reserved_capacity_fallback_options: NotRequired[ReservedCapacityFallbackOptionsRequestDict]
