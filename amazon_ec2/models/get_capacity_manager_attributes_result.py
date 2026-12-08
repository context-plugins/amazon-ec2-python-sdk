from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.capacity_manager_status_get_capacity_manager_attributes_result import (
    CapacityManagerStatusGetCapacityManagerAttributesResultOrStr,
)
from .enums.ingestion_status import IngestionStatusOrStr


class GetCapacityManagerAttributesResult(SdkBaseModel):
    capacity_manager_status: Optional[CapacityManagerStatusGetCapacityManagerAttributesResultOrStr] = Field(
        default=UNSET, alias="CapacityManagerStatus"
    )
    """The current status of Capacity Manager."""

    organizations_access: Optional[bool] = Field(default=UNSET, alias="OrganizationsAccess")
    """Indicates whether Organizations access is enabled for cross-account data aggregation."""

    data_export_count: Optional[int] = Field(default=UNSET, alias="DataExportCount")
    """The number of active data export configurations for this account. This count includes all data exports regardless
    of their current delivery status."""

    ingestion_status: Optional[IngestionStatusOrStr] = Field(default=UNSET, alias="IngestionStatus")
    """The current data ingestion status. Initial ingestion may take several hours after enabling Capacity Manager."""

    ingestion_status_message: Optional[str] = Field(default=UNSET, alias="IngestionStatusMessage")
    """A descriptive message providing additional details about the current ingestion status. This may include error
    information if ingestion has failed or progress details during initial setup."""

    earliest_datapoint_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EarliestDatapointTimestamp")
    """The timestamp of the earliest data point available in Capacity Manager, in milliseconds since epoch. This
    indicates how far back historical data is available for queries."""

    latest_datapoint_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestDatapointTimestamp")
    """The timestamp of the most recent data point ingested by Capacity Manager, in milliseconds since epoch. This
    indicates how current your capacity data is."""


class GetCapacityManagerAttributesResultDict(TypedDict):
    capacity_manager_status: NotRequired[CapacityManagerStatusGetCapacityManagerAttributesResultOrStr]
    organizations_access: NotRequired[bool]
    data_export_count: NotRequired[int]
    ingestion_status: NotRequired[IngestionStatusOrStr]
    ingestion_status_message: NotRequired[str]
    earliest_datapoint_timestamp: NotRequired[RFC3339DateTime]
    latest_datapoint_timestamp: NotRequired[RFC3339DateTime]
