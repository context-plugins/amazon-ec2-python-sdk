from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTrafficMirrorFilterRuleResult(SdkBaseModel):
    traffic_mirror_filter_rule_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterRuleId")
    """The ID of the deleted Traffic Mirror rule."""


class DeleteTrafficMirrorFilterRuleResultDict(TypedDict):
    traffic_mirror_filter_rule_id: NotRequired[str]
