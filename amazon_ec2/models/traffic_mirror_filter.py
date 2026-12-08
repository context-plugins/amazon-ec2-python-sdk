from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.network_service import NetworkServiceOrStr
from .tag_model import TagModel, TagModelDict
from .traffic_mirror_filter_rule import TrafficMirrorFilterRule, TrafficMirrorFilterRuleDict


class TrafficMirrorFilter(SdkBaseModel):
    traffic_mirror_filter_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter."""

    ingress_filter_rules: Optional[list[TrafficMirrorFilterRule]] = Field(default=UNSET, alias="IngressFilterRules")
    """Information about the ingress rules that are associated with the Traffic Mirror filter."""

    egress_filter_rules: Optional[list[TrafficMirrorFilterRule]] = Field(default=UNSET, alias="EgressFilterRules")
    """Information about the egress rules that are associated with the Traffic Mirror filter."""

    network_services: Optional[list[NetworkServiceOrStr]] = Field(default=UNSET, alias="NetworkServices")
    """The network service traffic that is associated with the Traffic Mirror filter."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the Traffic Mirror filter."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the Traffic Mirror filter."""


class TrafficMirrorFilterDict(TypedDict):
    traffic_mirror_filter_id: NotRequired[str]
    ingress_filter_rules: NotRequired[list[TrafficMirrorFilterRuleDict]]
    egress_filter_rules: NotRequired[list[TrafficMirrorFilterRuleDict]]
    network_services: NotRequired[list[NetworkServiceOrStr]]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
