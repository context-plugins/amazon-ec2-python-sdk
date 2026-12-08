from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteCapacityManagerDataExportRequest(SdkBaseModel):
    action: Literal["DeleteCapacityManagerDataExport"] = Field(
        default="DeleteCapacityManagerDataExport", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_manager_data_export_id: str = Field(alias="CapacityManagerDataExportId")
    """The unique identifier of the data export configuration to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteCapacityManagerDataExportRequestDict(TypedDict):
    action: Literal["DeleteCapacityManagerDataExport"]
    version: Literal["2016-11-15"]
    capacity_manager_data_export_id: str
    dry_run: NotRequired[bool]
