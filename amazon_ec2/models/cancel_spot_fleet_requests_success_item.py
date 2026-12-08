from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.current_spot_fleet_request_state import CurrentSpotFleetRequestStateOrStr
from .enums.previous_spot_fleet_request_state import PreviousSpotFleetRequestStateOrStr


class CancelSpotFleetRequestsSuccessItem(SdkBaseModel):
    current_spot_fleet_request_state: Optional[CurrentSpotFleetRequestStateOrStr] = Field(
        default=UNSET, alias="CurrentSpotFleetRequestState"
    )
    """The current state of the Spot Fleet request."""

    previous_spot_fleet_request_state: Optional[PreviousSpotFleetRequestStateOrStr] = Field(
        default=UNSET, alias="PreviousSpotFleetRequestState"
    )
    """The previous state of the Spot Fleet request."""

    spot_fleet_request_id: Optional[str] = Field(default=UNSET, alias="SpotFleetRequestId")
    """The ID of the Spot Fleet request."""


class CancelSpotFleetRequestsSuccessItemDict(TypedDict):
    current_spot_fleet_request_state: NotRequired[CurrentSpotFleetRequestStateOrStr]
    previous_spot_fleet_request_state: NotRequired[PreviousSpotFleetRequestStateOrStr]
    spot_fleet_request_id: NotRequired[str]
