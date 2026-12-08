from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetConsoleOutputResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time at which the output was last updated."""

    output: Optional[str] = Field(default=UNSET, alias="Output")
    """The console output, base64-encoded. If you are using a command line tool, the tool decodes the output for you."""


class GetConsoleOutputResultDict(TypedDict):
    instance_id: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
    output: NotRequired[str]
