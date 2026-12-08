from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTrafficMirrorFilterRuleRequest(SdkBaseModel):
    traffic_mirror_filter_rule_id: str = Field(alias="TrafficMirrorFilterRuleId")
    """The ID of the Traffic Mirror rule."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteTrafficMirrorFilterRuleRequestDict(TypedDict):
    traffic_mirror_filter_rule_id: str
    dry_run: NotRequired[bool]
