from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_data import FleetData, FleetDataDict


class DescribeFleetsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    fleets: Optional[list[FleetData]] = Field(default=UNSET, alias="Fleets")
    """Information about the EC2 Fleets."""


class DescribeFleetsResultDict(TypedDict):
    next_token: NotRequired[str]
    fleets: NotRequired[list[FleetDataDict]]
