from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_log_delivery_status import VerifiedAccessLogDeliveryStatus, VerifiedAccessLogDeliveryStatusDict


class VerifiedAccessLogS3Destination(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether logging is enabled."""

    delivery_status: Optional[VerifiedAccessLogDeliveryStatus] = Field(default=UNSET, alias="DeliveryStatus")
    bucket_name: Optional[str] = Field(default=UNSET, alias="BucketName")
    """The bucket name."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The bucket prefix."""

    bucket_owner: Optional[str] = Field(default=UNSET, alias="BucketOwner")
    """The Amazon Web Services account number that owns the bucket."""


class VerifiedAccessLogS3DestinationDict(TypedDict):
    enabled: NotRequired[bool]
    delivery_status: NotRequired[VerifiedAccessLogDeliveryStatusDict]
    bucket_name: NotRequired[str]
    prefix: NotRequired[str]
    bucket_owner: NotRequired[str]
