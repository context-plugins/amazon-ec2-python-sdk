from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_adjustment_details import (
    CapacityReservationAdjustmentDetails,
    CapacityReservationAdjustmentDetailsDict,
)
from .enums.adjustment_status_modify_capacity_reservation_result import (
    AdjustmentStatusModifyCapacityReservationResultOrStr,
)


class ModifyCapacityReservationResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, it returns an error."""

    adjustment_status: Optional[AdjustmentStatusModifyCapacityReservationResultOrStr] = Field(
        default=UNSET, alias="AdjustmentStatus"
    )
    """The status of the requested modification. For a description of each possible value, see the adjustmentStatus
    field of the CapacityReservation data type."""

    adjustment_details: Optional[CapacityReservationAdjustmentDetails] = Field(default=UNSET, alias="AdjustmentDetails")


class ModifyCapacityReservationResultDict(TypedDict):
    return_: NotRequired[bool]
    adjustment_status: NotRequired[AdjustmentStatusModifyCapacityReservationResultOrStr]
    adjustment_details: NotRequired[CapacityReservationAdjustmentDetailsDict]
