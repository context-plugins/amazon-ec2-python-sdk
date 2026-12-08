from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_instance import ActiveInstance, ActiveInstanceDict


class DescribeSpotFleetInstancesResponse(SdkBaseModel):
    active_instances: Optional[list[ActiveInstance]] = Field(default=UNSET, alias="ActiveInstances")
    """The running instances. This list is refreshed periodically and might be out of date."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    spot_fleet_request_id: Optional[str] = Field(default=UNSET, alias="SpotFleetRequestId")
    """The ID of the Spot Fleet request."""


class DescribeSpotFleetInstancesResponseDict(TypedDict):
    active_instances: NotRequired[list[ActiveInstanceDict]]
    next_token: NotRequired[str]
    spot_fleet_request_id: NotRequired[str]
