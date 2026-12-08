from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestSpotFleetResponse(SdkBaseModel):
    spot_fleet_request_id: Optional[str] = Field(default=UNSET, alias="SpotFleetRequestId")
    """The ID of the Spot Fleet request."""


class RequestSpotFleetResponseDict(TypedDict):
    spot_fleet_request_id: NotRequired[str]
