from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_manager_data_export_response import (
    CapacityManagerDataExportResponse,
    CapacityManagerDataExportResponseDict,
)


class DescribeCapacityManagerDataExportsResult(SdkBaseModel):
    capacity_manager_data_exports: Optional[list[CapacityManagerDataExportResponse]] = Field(
        default=UNSET, alias="CapacityManagerDataExports"
    )
    """Information about the data export configurations, including export settings, delivery status, and recent
    activity."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityManagerDataExportsResultDict(TypedDict):
    capacity_manager_data_exports: NotRequired[list[CapacityManagerDataExportResponseDict]]
    next_token: NotRequired[str]
