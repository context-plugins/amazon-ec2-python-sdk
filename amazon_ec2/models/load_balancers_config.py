from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classic_load_balancers_config import ClassicLoadBalancersConfig, ClassicLoadBalancersConfigDict
from .target_groups_config import TargetGroupsConfig, TargetGroupsConfigDict


class LoadBalancersConfig(SdkBaseModel):
    classic_load_balancers_config: Optional[ClassicLoadBalancersConfig] = Field(
        default=UNSET, alias="ClassicLoadBalancersConfig"
    )
    target_groups_config: Optional[TargetGroupsConfig] = Field(default=UNSET, alias="TargetGroupsConfig")


class LoadBalancersConfigDict(TypedDict):
    classic_load_balancers_config: NotRequired[ClassicLoadBalancersConfigDict]
    target_groups_config: NotRequired[TargetGroupsConfigDict]
