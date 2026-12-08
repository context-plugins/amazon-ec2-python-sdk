from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_format import FileFormatOrStr


class DestinationOptionsRequest(SdkBaseModel):
    file_format: Optional[FileFormatOrStr] = Field(default=UNSET, alias="FileFormat")
    """The format for the flow log. The default is plain-text."""

    hive_compatible_partitions: Optional[bool] = Field(default=UNSET, alias="HiveCompatiblePartitions")
    """Indicates whether to use Hive-compatible prefixes for flow logs stored in Amazon S3. The default is false."""

    per_hour_partition: Optional[bool] = Field(default=UNSET, alias="PerHourPartition")
    """Indicates whether to partition the flow log per hour. This reduces the cost and response time for queries. The
    default is false."""


class DestinationOptionsRequestDict(TypedDict):
    file_format: NotRequired[FileFormatOrStr]
    hive_compatible_partitions: NotRequired[bool]
    per_hour_partition: NotRequired[bool]
