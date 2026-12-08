from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances_configuration import ReservedInstancesConfiguration, ReservedInstancesConfigurationDict


class ReservedInstancesModificationResult(SdkBaseModel):
    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesId")
    """The ID for the Reserved Instances that were created as part of the modification request. This field is only
    available when the modification is fulfilled."""

    target_configuration: Optional[ReservedInstancesConfiguration] = Field(default=UNSET, alias="TargetConfiguration")


class ReservedInstancesModificationResultDict(TypedDict):
    reserved_instances_id: NotRequired[str]
    target_configuration: NotRequired[ReservedInstancesConfigurationDict]
