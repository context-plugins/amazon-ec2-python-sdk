from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spot_fleet_request_config import SpotFleetRequestConfig, SpotFleetRequestConfigDict


class DescribeSpotFleetRequestsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    spot_fleet_request_configs: Optional[list[SpotFleetRequestConfig]] = Field(
        default=UNSET, alias="SpotFleetRequestConfigs"
    )
    """Information about the configuration of your Spot Fleet."""


class DescribeSpotFleetRequestsResponseDict(TypedDict):
    next_token: NotRequired[str]
    spot_fleet_request_configs: NotRequired[list[SpotFleetRequestConfigDict]]
