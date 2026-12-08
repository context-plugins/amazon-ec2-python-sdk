from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_log_cloud_watch_logs_destination_options import (
    VerifiedAccessLogCloudWatchLogsDestinationOptions,
    VerifiedAccessLogCloudWatchLogsDestinationOptionsDict,
)
from .verified_access_log_kinesis_data_firehose_destination_options import (
    VerifiedAccessLogKinesisDataFirehoseDestinationOptions,
    VerifiedAccessLogKinesisDataFirehoseDestinationOptionsDict,
)
from .verified_access_log_s3_destination_options import (
    VerifiedAccessLogS3DestinationOptions,
    VerifiedAccessLogS3DestinationOptionsDict,
)


class VerifiedAccessLogOptions(SdkBaseModel):
    s3: Optional[VerifiedAccessLogS3DestinationOptions] = Field(default=UNSET, alias="S3")
    cloud_watch_logs: Optional[VerifiedAccessLogCloudWatchLogsDestinationOptions] = Field(
        default=UNSET, alias="CloudWatchLogs"
    )
    kinesis_data_firehose: Optional[VerifiedAccessLogKinesisDataFirehoseDestinationOptions] = Field(
        default=UNSET, alias="KinesisDataFirehose"
    )
    log_version: Optional[str] = Field(default=UNSET, alias="LogVersion")
    """The logging version. Valid values: ocsf-0.1 | ocsf-1.0.0-rc.2"""

    include_trust_context: Optional[bool] = Field(default=UNSET, alias="IncludeTrustContext")
    """Indicates whether to include trust data sent by trust providers in the logs."""


class VerifiedAccessLogOptionsDict(TypedDict):
    s3: NotRequired[VerifiedAccessLogS3DestinationOptionsDict]
    cloud_watch_logs: NotRequired[VerifiedAccessLogCloudWatchLogsDestinationOptionsDict]
    kinesis_data_firehose: NotRequired[VerifiedAccessLogKinesisDataFirehoseDestinationOptionsDict]
    log_version: NotRequired[str]
    include_trust_context: NotRequired[bool]
