from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SuccessfulSuppressionResponseObject(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    suppress_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SuppressAt")
    """The date and time when suppression started."""

    resume_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ResumeAt")
    """The date and time when suppression ends and health checks resume."""


class SuccessfulSuppressionResponseObjectDict(TypedDict):
    instance_id: NotRequired[str]
    suppress_at: NotRequired[RFC3339DateTime]
    resume_at: NotRequired[RFC3339DateTime]
