from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_format_variant_ifszad import OutputFormatVariantIfszadOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateCapacityManagerDataExportRequest(SdkBaseModel):
    action: Literal["CreateCapacityManagerDataExport"] = Field(
        default="CreateCapacityManagerDataExport", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    s3_bucket_name: str = Field(alias="S3BucketName")
    """The name of the S3 bucket where the capacity data export files will be delivered. The bucket must exist and you
    must have write permissions to it."""

    s3_bucket_prefix: Optional[str] = Field(default=UNSET, alias="S3BucketPrefix")
    """The S3 key prefix for the exported data files. This allows you to organize exports in a specific folder structure
    within your bucket. If not specified, files are placed at the bucket root."""

    schedule: Literal["hourly"] = Field(default="hourly", alias="Schedule")
    """The frequency at which data exports are generated."""

    output_format: OutputFormatVariantIfszadOrStr = Field(alias="OutputFormat")
    """The file format for the exported data. Parquet format is recommended for large datasets and better
    compression."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the data export configuration. You can tag the export for organization and cost tracking
    purposes."""


class ActionCreateCapacityManagerDataExportRequestDict(TypedDict):
    action: Literal["CreateCapacityManagerDataExport"]
    version: Literal["2016-11-15"]
    s3_bucket_name: str
    s3_bucket_prefix: NotRequired[str]
    schedule: Literal["hourly"]
    output_format: OutputFormatVariantIfszadOrStr
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
