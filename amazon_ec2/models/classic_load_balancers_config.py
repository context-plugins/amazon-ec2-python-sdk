from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classic_load_balancer import ClassicLoadBalancer, ClassicLoadBalancerDict


class ClassicLoadBalancersConfig(SdkBaseModel):
    classic_load_balancers: Optional[list[ClassicLoadBalancer]] = Field(default=UNSET, alias="ClassicLoadBalancers")
    """One or more Classic Load Balancers."""


class ClassicLoadBalancersConfigDict(TypedDict):
    classic_load_balancers: NotRequired[list[ClassicLoadBalancerDict]]
