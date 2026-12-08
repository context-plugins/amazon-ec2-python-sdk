from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNetworkInsightsPathRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_insights_path_id: str = Field(alias="NetworkInsightsPathId")
    """The ID of the path."""


class DeleteNetworkInsightsPathRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    network_insights_path_id: str
