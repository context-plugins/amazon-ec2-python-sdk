from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spot_instance_request import SpotInstanceRequest, SpotInstanceRequestDict


class DescribeSpotInstanceRequestsResult(SdkBaseModel):
    spot_instance_requests: Optional[list[SpotInstanceRequest]] = Field(default=UNSET, alias="SpotInstanceRequests")
    """The Spot Instance requests."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeSpotInstanceRequestsResultDict(TypedDict):
    spot_instance_requests: NotRequired[list[SpotInstanceRequestDict]]
    next_token: NotRequired[str]
