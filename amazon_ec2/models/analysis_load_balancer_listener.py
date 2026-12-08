from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalysisLoadBalancerListener(SdkBaseModel):
    load_balancer_port: Optional[int] = Field(default=UNSET, alias="LoadBalancerPort")
    """The port on which the load balancer is listening."""

    instance_port: Optional[int] = Field(default=UNSET, alias="InstancePort")
    """[Classic Load Balancers] The back-end port for the listener."""


class AnalysisLoadBalancerListenerDict(TypedDict):
    load_balancer_port: NotRequired[int]
    instance_port: NotRequired[int]
