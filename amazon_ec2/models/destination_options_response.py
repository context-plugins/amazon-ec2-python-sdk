from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_format_destination_options_response import FileFormatDestinationOptionsResponseOrStr


class DestinationOptionsResponse(SdkBaseModel):
    file_format: Optional[FileFormatDestinationOptionsResponseOrStr] = Field(default=UNSET, alias="FileFormat")
    """The format for the flow log."""

    hive_compatible_partitions: Optional[bool] = Field(default=UNSET, alias="HiveCompatiblePartitions")
    """Indicates whether to use Hive-compatible prefixes for flow logs stored in Amazon S3."""

    per_hour_partition: Optional[bool] = Field(default=UNSET, alias="PerHourPartition")
    """Indicates whether to partition the flow log per hour."""


class DestinationOptionsResponseDict(TypedDict):
    file_format: NotRequired[FileFormatDestinationOptionsResponseOrStr]
    hive_compatible_partitions: NotRequired[bool]
    per_hour_partition: NotRequired[bool]
