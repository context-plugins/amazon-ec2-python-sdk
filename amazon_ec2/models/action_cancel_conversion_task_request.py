from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCancelConversionTaskRequest(SdkBaseModel):
    action: Literal["CancelConversionTask"] = Field(default="CancelConversionTask", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    conversion_task_id: str = Field(alias="ConversionTaskId")
    """The ID of the conversion task."""

    reason_message: Optional[str] = Field(default=UNSET, alias="ReasonMessage")
    """The reason for canceling the conversion task."""


class ActionCancelConversionTaskRequestDict(TypedDict):
    action: Literal["CancelConversionTask"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    conversion_task_id: str
    reason_message: NotRequired[str]
