from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCapacityManagerDataExportResult(SdkBaseModel):
    capacity_manager_data_export_id: Optional[str] = Field(default=UNSET, alias="CapacityManagerDataExportId")
    """The unique identifier for the created data export configuration. Use this ID to reference the export in other API
    calls."""


class CreateCapacityManagerDataExportResultDict(TypedDict):
    capacity_manager_data_export_id: NotRequired[str]
