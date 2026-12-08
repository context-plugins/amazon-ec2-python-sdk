from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_log_delivery_status import VerifiedAccessLogDeliveryStatus, VerifiedAccessLogDeliveryStatusDict


class VerifiedAccessLogKinesisDataFirehoseDestination(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether logging is enabled."""

    delivery_status: Optional[VerifiedAccessLogDeliveryStatus] = Field(default=UNSET, alias="DeliveryStatus")
    delivery_stream: Optional[str] = Field(default=UNSET, alias="DeliveryStream")
    """The ID of the delivery stream."""


class VerifiedAccessLogKinesisDataFirehoseDestinationDict(TypedDict):
    enabled: NotRequired[bool]
    delivery_status: NotRequired[VerifiedAccessLogDeliveryStatusDict]
    delivery_stream: NotRequired[str]
