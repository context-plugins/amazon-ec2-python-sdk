from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActionModifyCapacityReservationFleetRequest(SdkBaseModel):
    action: Literal["ModifyCapacityReservationFleet"] = Field(default="ModifyCapacityReservationFleet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_fleet_id: str = Field(alias="CapacityReservationFleetId")
    """The ID of the Capacity Reservation Fleet to modify."""

    total_target_capacity: Optional[int] = Field(default=UNSET, alias="TotalTargetCapacity")
    """The total number of capacity units to be reserved by the Capacity Reservation Fleet. This value, together with
    the instance type weights that you assign to each instance type used by the Fleet determine the number of instances
    for which the Fleet reserves capacity. Both values are based on units that make sense for your workload. For more
    information, see Total target capacity in the Amazon EC2 User Guide."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time at which the Capacity Reservation Fleet expires. When the Capacity Reservation Fleet expires,
    its state changes to expired and all of the Capacity Reservations in the Fleet expire. The Capacity Reservation
    Fleet expires within an hour after the specified time. For example, if you specify 5/31/2019, 13:30:55, the Capacity
    Reservation Fleet is guaranteed to expire between 13:30:55 and 14:30:55 on 5/31/2019. You can't specify EndDate and
    RemoveEndDate in the same request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    remove_end_date: Optional[bool] = Field(default=UNSET, alias="RemoveEndDate")
    """Indicates whether to remove the end date from the Capacity Reservation Fleet. If you remove the end date, the
    Capacity Reservation Fleet does not expire and it remains active until you explicitly cancel it using the
    CancelCapacityReservationFleet action. You can't specify RemoveEndDate and EndDate in the same request."""


class ActionModifyCapacityReservationFleetRequestDict(TypedDict):
    action: Literal["ModifyCapacityReservationFleet"]
    version: Literal["2016-11-15"]
    capacity_reservation_fleet_id: str
    total_target_capacity: NotRequired[int]
    end_date: NotRequired[RFC3339DateTime]
    dry_run: NotRequired[bool]
    remove_end_date: NotRequired[bool]
