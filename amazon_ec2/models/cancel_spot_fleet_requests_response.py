from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cancel_spot_fleet_requests_error_item import (
    CancelSpotFleetRequestsErrorItem,
    CancelSpotFleetRequestsErrorItemDict,
)
from .cancel_spot_fleet_requests_success_item import (
    CancelSpotFleetRequestsSuccessItem,
    CancelSpotFleetRequestsSuccessItemDict,
)


class CancelSpotFleetRequestsResponse(SdkBaseModel):
    successful_fleet_requests: Optional[list[CancelSpotFleetRequestsSuccessItem]] = Field(
        default=UNSET, alias="SuccessfulFleetRequests"
    )
    """Information about the Spot Fleet requests that are successfully canceled."""

    unsuccessful_fleet_requests: Optional[list[CancelSpotFleetRequestsErrorItem]] = Field(
        default=UNSET, alias="UnsuccessfulFleetRequests"
    )
    """Information about the Spot Fleet requests that are not successfully canceled."""


class CancelSpotFleetRequestsResponseDict(TypedDict):
    successful_fleet_requests: NotRequired[list[CancelSpotFleetRequestsSuccessItemDict]]
    unsuccessful_fleet_requests: NotRequired[list[CancelSpotFleetRequestsErrorItemDict]]
