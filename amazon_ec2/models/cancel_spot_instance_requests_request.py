from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelSpotInstanceRequestsRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    spot_instance_request_ids: list[str] = Field(alias="SpotInstanceRequestIds")
    """The IDs of the Spot Instance requests."""


class CancelSpotInstanceRequestsRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    spot_instance_request_ids: list[str]
