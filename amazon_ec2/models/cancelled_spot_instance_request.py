from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_cancelled_spot_instance_request import StateCancelledSpotInstanceRequestOrStr


class CancelledSpotInstanceRequest(SdkBaseModel):
    spot_instance_request_id: Optional[str] = Field(default=UNSET, alias="SpotInstanceRequestId")
    """The ID of the Spot Instance request."""

    state: Optional[StateCancelledSpotInstanceRequestOrStr] = Field(default=UNSET, alias="State")
    """The state of the Spot Instance request."""


class CancelledSpotInstanceRequestDict(TypedDict):
    spot_instance_request_id: NotRequired[str]
    state: NotRequired[StateCancelledSpotInstanceRequestOrStr]
