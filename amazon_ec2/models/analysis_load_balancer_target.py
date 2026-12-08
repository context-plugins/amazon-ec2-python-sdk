from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_component import AnalysisComponent, AnalysisComponentDict


class AnalysisLoadBalancerTarget(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The IP address."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    instance: Optional[AnalysisComponent] = Field(default=UNSET, alias="Instance")
    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port on which the target is listening."""


class AnalysisLoadBalancerTargetDict(TypedDict):
    address: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    instance: NotRequired[AnalysisComponentDict]
    port: NotRequired[int]
