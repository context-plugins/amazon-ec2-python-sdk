from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePlacementGroupRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    group_name: str = Field(alias="GroupName")
    """The name of the placement group."""


class DeletePlacementGroupRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    group_name: str
