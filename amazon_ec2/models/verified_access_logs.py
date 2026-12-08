from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_log_cloud_watch_logs_destination import (
    VerifiedAccessLogCloudWatchLogsDestination,
    VerifiedAccessLogCloudWatchLogsDestinationDict,
)
from .verified_access_log_kinesis_data_firehose_destination import (
    VerifiedAccessLogKinesisDataFirehoseDestination,
    VerifiedAccessLogKinesisDataFirehoseDestinationDict,
)
from .verified_access_log_s3_destination import VerifiedAccessLogS3Destination, VerifiedAccessLogS3DestinationDict


class VerifiedAccessLogs(SdkBaseModel):
    s3: Optional[VerifiedAccessLogS3Destination] = Field(default=UNSET, alias="S3")
    cloud_watch_logs: Optional[VerifiedAccessLogCloudWatchLogsDestination] = Field(
        default=UNSET, alias="CloudWatchLogs"
    )
    kinesis_data_firehose: Optional[VerifiedAccessLogKinesisDataFirehoseDestination] = Field(
        default=UNSET, alias="KinesisDataFirehose"
    )
    log_version: Optional[str] = Field(default=UNSET, alias="LogVersion")
    """The log version."""

    include_trust_context: Optional[bool] = Field(default=UNSET, alias="IncludeTrustContext")
    """Indicates whether trust data is included in the logs."""


class VerifiedAccessLogsDict(TypedDict):
    s3: NotRequired[VerifiedAccessLogS3DestinationDict]
    cloud_watch_logs: NotRequired[VerifiedAccessLogCloudWatchLogsDestinationDict]
    kinesis_data_firehose: NotRequired[VerifiedAccessLogKinesisDataFirehoseDestinationDict]
    log_version: NotRequired[str]
    include_trust_context: NotRequired[bool]
