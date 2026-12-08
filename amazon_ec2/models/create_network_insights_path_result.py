from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_path import NetworkInsightsPath, NetworkInsightsPathDict


class CreateNetworkInsightsPathResult(SdkBaseModel):
    network_insights_path: Optional[NetworkInsightsPath] = Field(default=UNSET, alias="NetworkInsightsPath")


class CreateNetworkInsightsPathResultDict(TypedDict):
    network_insights_path: NotRequired[NetworkInsightsPathDict]
