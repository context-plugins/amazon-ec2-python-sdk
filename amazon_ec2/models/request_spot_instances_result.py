from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spot_instance_request import SpotInstanceRequest, SpotInstanceRequestDict


class RequestSpotInstancesResult(SdkBaseModel):
    spot_instance_requests: Optional[list[SpotInstanceRequest]] = Field(default=UNSET, alias="SpotInstanceRequests")
    """The Spot Instance requests."""


class RequestSpotInstancesResultDict(TypedDict):
    spot_instance_requests: NotRequired[list[SpotInstanceRequestDict]]
