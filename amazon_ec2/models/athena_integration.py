from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.partition_load_frequency import PartitionLoadFrequencyOrStr


class AthenaIntegration(SdkBaseModel):
    integration_result_s3_destination_arn: str = Field(alias="IntegrationResultS3DestinationArn")
    """The location in Amazon S3 to store the generated CloudFormation template."""

    partition_load_frequency: PartitionLoadFrequencyOrStr = Field(alias="PartitionLoadFrequency")
    """The schedule for adding new partitions to the table."""

    partition_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PartitionStartDate")
    """The start date for the partition."""

    partition_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PartitionEndDate")
    """The end date for the partition."""


class AthenaIntegrationDict(TypedDict):
    integration_result_s3_destination_arn: str
    partition_load_frequency: PartitionLoadFrequencyOrStr
    partition_start_date: NotRequired[RFC3339DateTime]
    partition_end_date: NotRequired[RFC3339DateTime]
