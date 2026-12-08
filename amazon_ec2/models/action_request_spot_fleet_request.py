from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spot_fleet_request_config_data import SpotFleetRequestConfigData, SpotFleetRequestConfigDataDict


class ActionRequestSpotFleetRequest(SdkBaseModel):
    action: Literal["RequestSpotFleet"] = Field(default="RequestSpotFleet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    spot_fleet_request_config: SpotFleetRequestConfigData = Field(alias="SpotFleetRequestConfig")


class ActionRequestSpotFleetRequestDict(TypedDict):
    action: Literal["RequestSpotFleet"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    spot_fleet_request_config: SpotFleetRequestConfigDataDict
