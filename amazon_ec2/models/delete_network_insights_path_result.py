from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNetworkInsightsPathResult(SdkBaseModel):
    network_insights_path_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsPathId")
    """The ID of the path."""


class DeleteNetworkInsightsPathResultDict(TypedDict):
    network_insights_path_id: NotRequired[str]
