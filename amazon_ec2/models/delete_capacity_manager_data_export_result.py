from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCapacityManagerDataExportResult(SdkBaseModel):
    capacity_manager_data_export_id: Optional[str] = Field(default=UNSET, alias="CapacityManagerDataExportId")
    """The unique identifier of the deleted data export configuration."""


class DeleteCapacityManagerDataExportResultDict(TypedDict):
    capacity_manager_data_export_id: NotRequired[str]
