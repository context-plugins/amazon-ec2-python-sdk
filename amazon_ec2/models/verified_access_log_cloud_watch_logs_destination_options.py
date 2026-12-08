from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifiedAccessLogCloudWatchLogsDestinationOptions(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Indicates whether logging is enabled."""

    log_group: Optional[str] = Field(default=UNSET, alias="LogGroup")
    """The ID of the CloudWatch Logs log group."""


class VerifiedAccessLogCloudWatchLogsDestinationOptionsDict(TypedDict):
    enabled: bool
    log_group: NotRequired[str]
