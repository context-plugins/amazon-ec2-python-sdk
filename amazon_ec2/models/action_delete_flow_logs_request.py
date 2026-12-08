from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteFlowLogsRequest(SdkBaseModel):
    action: Literal["DeleteFlowLogs"] = Field(default="DeleteFlowLogs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    flow_log_ids: list[str] = Field(alias="FlowLogIds")
    """One or more flow log IDs. Constraint: Maximum of 1000 flow log IDs."""


class ActionDeleteFlowLogsRequestDict(TypedDict):
    action: Literal["DeleteFlowLogs"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    flow_log_ids: list[str]
