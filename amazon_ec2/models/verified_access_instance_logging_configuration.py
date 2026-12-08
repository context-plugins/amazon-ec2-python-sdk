from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_logs import VerifiedAccessLogs, VerifiedAccessLogsDict


class VerifiedAccessInstanceLoggingConfiguration(SdkBaseModel):
    verified_access_instance_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessInstanceId")
    """The ID of the Amazon Web Services Verified Access instance."""

    access_logs: Optional[VerifiedAccessLogs] = Field(default=UNSET, alias="AccessLogs")


class VerifiedAccessInstanceLoggingConfigurationDict(TypedDict):
    verified_access_instance_id: NotRequired[str]
    access_logs: NotRequired[VerifiedAccessLogsDict]
