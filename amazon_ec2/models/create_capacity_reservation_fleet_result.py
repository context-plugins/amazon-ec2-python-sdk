from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_match_criteria_create_capacity_reservation_fleet_result import (
    InstanceMatchCriteriaCreateCapacityReservationFleetResultOrStr,
)
from .enums.state_create_capacity_reservation_fleet_result import StateCreateCapacityReservationFleetResultOrStr
from .enums.tenancy_create_capacity_reservation_fleet_result import TenancyCreateCapacityReservationFleetResultOrStr
from .fleet_capacity_reservation import FleetCapacityReservation, FleetCapacityReservationDict
from .tag_model import TagModel, TagModelDict


class CreateCapacityReservationFleetResult(SdkBaseModel):
    capacity_reservation_fleet_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationFleetId")
    """The ID of the Capacity Reservation Fleet."""

    state: Optional[StateCreateCapacityReservationFleetResultOrStr] = Field(default=UNSET, alias="State")
    """The status of the Capacity Reservation Fleet."""

    total_target_capacity: Optional[int] = Field(default=UNSET, alias="TotalTargetCapacity")
    """The total number of capacity units for which the Capacity Reservation Fleet reserves capacity."""

    total_fulfilled_capacity: Optional[float] = Field(default=UNSET, alias="TotalFulfilledCapacity")
    """The requested capacity units that have been successfully reserved."""

    instance_match_criteria: Optional[InstanceMatchCriteriaCreateCapacityReservationFleetResultOrStr] = Field(
        default=UNSET, alias="InstanceMatchCriteria"
    )
    """The instance matching criteria for the Capacity Reservation Fleet."""

    allocation_strategy: Optional[str] = Field(default=UNSET, alias="AllocationStrategy")
    """The allocation strategy used by the Capacity Reservation Fleet."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time at which the Capacity Reservation Fleet was created."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time at which the Capacity Reservation Fleet expires."""

    tenancy: Optional[TenancyCreateCapacityReservationFleetResultOrStr] = Field(default=UNSET, alias="Tenancy")
    """Indicates the tenancy of Capacity Reservation Fleet."""

    fleet_capacity_reservations: Optional[list[FleetCapacityReservation]] = Field(
        default=UNSET, alias="FleetCapacityReservations"
    )
    """Information about the individual Capacity Reservations in the Capacity Reservation Fleet."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the Capacity Reservation Fleet."""


class CreateCapacityReservationFleetResultDict(TypedDict):
    capacity_reservation_fleet_id: NotRequired[str]
    state: NotRequired[StateCreateCapacityReservationFleetResultOrStr]
    total_target_capacity: NotRequired[int]
    total_fulfilled_capacity: NotRequired[float]
    instance_match_criteria: NotRequired[InstanceMatchCriteriaCreateCapacityReservationFleetResultOrStr]
    allocation_strategy: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    tenancy: NotRequired[TenancyCreateCapacityReservationFleetResultOrStr]
    fleet_capacity_reservations: NotRequired[list[FleetCapacityReservationDict]]
    tags: NotRequired[list[TagModelDict]]
