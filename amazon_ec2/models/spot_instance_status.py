from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SpotInstanceStatus(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The status code. For a list of status codes, see Spot request status codes in the Amazon EC2 User Guide."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The description for the status code."""

    update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateTime")
    """The date and time of the most recent status update, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ)."""


class SpotInstanceStatusDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    update_time: NotRequired[RFC3339DateTime]
