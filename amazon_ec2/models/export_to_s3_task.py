from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.container_format import ContainerFormatOrStr
from .enums.disk_image_format_amazon_elastic_compute_cloud_operations_api import (
    DiskImageFormatAmazonElasticComputeCloudOperationsApiOrStr,
)


class ExportToS3Task(SdkBaseModel):
    container_format: Optional[ContainerFormatOrStr] = Field(default=UNSET, alias="ContainerFormat")
    """The container format used to combine disk images with metadata (such as OVF). If absent, only the disk image is
    exported."""

    disk_image_format: Optional[DiskImageFormatAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="DiskImageFormat"
    )
    """The format for the exported image."""

    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The Amazon S3 bucket for the destination image. The destination bucket must exist and have an access control list
    (ACL) attached that specifies the Region-specific canonical account ID for the Grantee. For more information about
    the ACL to your S3 bucket, see Prerequisites in the VM Import/Export User Guide."""

    s3_key: Optional[str] = Field(default=UNSET, alias="S3Key")
    """The encryption key for your S3 bucket."""


class ExportToS3TaskDict(TypedDict):
    container_format: NotRequired[ContainerFormatOrStr]
    disk_image_format: NotRequired[DiskImageFormatAmazonElasticComputeCloudOperationsApiOrStr]
    s3_bucket: NotRequired[str]
    s3_key: NotRequired[str]
