from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UnsuccessfulSuppressionResponseObject(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    suppress_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SuppressAt")
    """The date and time when suppression was attempted."""

    resume_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ResumeAt")
    """The date and time when health checks would have resumed."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason the suppression failed."""


class UnsuccessfulSuppressionResponseObjectDict(TypedDict):
    instance_id: NotRequired[str]
    suppress_at: NotRequired[RFC3339DateTime]
    resume_at: NotRequired[RFC3339DateTime]
    reason: NotRequired[str]
