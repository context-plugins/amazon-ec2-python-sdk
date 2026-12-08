from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetConsoleOutputRequest(SdkBaseModel):
    action: Literal["GetConsoleOutput"] = Field(default="GetConsoleOutput", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    latest: Optional[bool] = Field(default=UNSET, alias="Latest")
    """When enabled, retrieves the latest console output for the instance. Default: disabled (false)"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetConsoleOutputRequestDict(TypedDict):
    action: Literal["GetConsoleOutput"]
    version: Literal["2016-11-15"]
    instance_id: str
    latest: NotRequired[bool]
    dry_run: NotRequired[bool]
