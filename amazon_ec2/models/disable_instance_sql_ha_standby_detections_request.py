from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableInstanceSqlHaStandbyDetectionsRequest(SdkBaseModel):
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The IDs of the instances to disable from SQL Server High Availability standby detection monitoring."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisableInstanceSqlHaStandbyDetectionsRequestDict(TypedDict):
    instance_ids: list[str]
    dry_run: NotRequired[bool]
