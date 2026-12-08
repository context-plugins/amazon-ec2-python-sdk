from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cancelled_spot_instance_request import CancelledSpotInstanceRequest, CancelledSpotInstanceRequestDict


class CancelSpotInstanceRequestsResult(SdkBaseModel):
    cancelled_spot_instance_requests: Optional[list[CancelledSpotInstanceRequest]] = Field(
        default=UNSET, alias="CancelledSpotInstanceRequests"
    )
    """The Spot Instance requests."""


class CancelSpotInstanceRequestsResultDict(TypedDict):
    cancelled_spot_instance_requests: NotRequired[list[CancelledSpotInstanceRequestDict]]
