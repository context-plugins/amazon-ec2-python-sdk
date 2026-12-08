from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteNetworkInsightsPathRequest(SdkBaseModel):
    action: Literal["DeleteNetworkInsightsPath"] = Field(default="DeleteNetworkInsightsPath", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_insights_path_id: str = Field(alias="NetworkInsightsPathId")
    """The ID of the path."""


class ActionDeleteNetworkInsightsPathRequestDict(TypedDict):
    action: Literal["DeleteNetworkInsightsPath"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    network_insights_path_id: str
