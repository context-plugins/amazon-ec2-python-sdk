from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportTransitGatewayRoutesResult(SdkBaseModel):
    s3_location: Optional[str] = Field(default=UNSET, alias="S3Location")
    """The URL of the exported file in Amazon S3. For example,
    s3://bucket_name/VPCTransitGateway/TransitGatewayRouteTables/file_name."""


class ExportTransitGatewayRoutesResultDict(TypedDict):
    s3_location: NotRequired[str]
