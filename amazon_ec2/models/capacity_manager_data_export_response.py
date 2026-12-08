from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.latest_delivery_status import LatestDeliveryStatusOrStr
from .enums.output_format import OutputFormatOrStr
from .enums.schedule import ScheduleOrStr
from .tag_model import TagModel, TagModelDict


class CapacityManagerDataExportResponse(SdkBaseModel):
    capacity_manager_data_export_id: Optional[str] = Field(default=UNSET, alias="CapacityManagerDataExportId")
    """The unique identifier for the data export configuration."""

    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="S3BucketName")
    """The name of the S3 bucket where export files are delivered."""

    s3_bucket_prefix: Optional[str] = Field(default=UNSET, alias="S3BucketPrefix")
    """The S3 key prefix used for organizing export files within the bucket."""

    schedule: Optional[ScheduleOrStr] = Field(default=UNSET, alias="Schedule")
    """The frequency at which data exports are generated."""

    output_format: Optional[OutputFormatOrStr] = Field(default=UNSET, alias="OutputFormat")
    """The file format of the exported data."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The timestamp when the data export configuration was created."""

    latest_delivery_status: Optional[LatestDeliveryStatusOrStr] = Field(default=UNSET, alias="LatestDeliveryStatus")
    """The status of the most recent export delivery."""

    latest_delivery_status_message: Optional[str] = Field(default=UNSET, alias="LatestDeliveryStatusMessage")
    """A message describing the status of the most recent export delivery, including any error details if the delivery
    failed."""

    latest_delivery_s3_location_uri: Optional[str] = Field(default=UNSET, alias="LatestDeliveryS3LocationUri")
    """The S3 URI of the most recently delivered export file."""

    latest_delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestDeliveryTime")
    """The timestamp when the most recent export was delivered to S3."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the data export configuration."""


class CapacityManagerDataExportResponseDict(TypedDict):
    capacity_manager_data_export_id: NotRequired[str]
    s3_bucket_name: NotRequired[str]
    s3_bucket_prefix: NotRequired[str]
    schedule: NotRequired[ScheduleOrStr]
    output_format: NotRequired[OutputFormatOrStr]
    create_time: NotRequired[RFC3339DateTime]
    latest_delivery_status: NotRequired[LatestDeliveryStatusOrStr]
    latest_delivery_status_message: NotRequired[str]
    latest_delivery_s3_location_uri: NotRequired[str]
    latest_delivery_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
