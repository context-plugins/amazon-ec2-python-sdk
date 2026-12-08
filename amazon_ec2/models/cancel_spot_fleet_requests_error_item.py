from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cancel_spot_fleet_requests_error import CancelSpotFleetRequestsError, CancelSpotFleetRequestsErrorDict


class CancelSpotFleetRequestsErrorItem(SdkBaseModel):
    error: Optional[CancelSpotFleetRequestsError] = Field(default=UNSET, alias="Error")
    spot_fleet_request_id: Optional[str] = Field(default=UNSET, alias="SpotFleetRequestId")
    """The ID of the Spot Fleet request."""


class CancelSpotFleetRequestsErrorItemDict(TypedDict):
    error: NotRequired[CancelSpotFleetRequestsErrorDict]
    spot_fleet_request_id: NotRequired[str]
