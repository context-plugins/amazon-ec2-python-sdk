from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_log_delivery_status import VerifiedAccessLogDeliveryStatus, VerifiedAccessLogDeliveryStatusDict


class VerifiedAccessLogCloudWatchLogsDestination(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether logging is enabled."""

    delivery_status: Optional[VerifiedAccessLogDeliveryStatus] = Field(default=UNSET, alias="DeliveryStatus")
    log_group: Optional[str] = Field(default=UNSET, alias="LogGroup")
    """The ID of the CloudWatch Logs log group."""


class VerifiedAccessLogCloudWatchLogsDestinationDict(TypedDict):
    enabled: NotRequired[bool]
    delivery_status: NotRequired[VerifiedAccessLogDeliveryStatusDict]
    log_group: NotRequired[str]
