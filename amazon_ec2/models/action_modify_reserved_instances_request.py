from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances_configuration import ReservedInstancesConfiguration, ReservedInstancesConfigurationDict


class ActionModifyReservedInstancesRequest(SdkBaseModel):
    action: Literal["ModifyReservedInstances"] = Field(default="ModifyReservedInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    reserved_instances_ids: list[str] = Field(alias="ReservedInstancesIds")
    """The IDs of the Reserved Instances to modify."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token you provide to ensure idempotency of your modification request. For more
    information, see Ensuring Idempotency."""

    target_configurations: list[ReservedInstancesConfiguration] = Field(alias="TargetConfigurations")
    """The configuration settings for the Reserved Instances to modify."""


class ActionModifyReservedInstancesRequestDict(TypedDict):
    action: Literal["ModifyReservedInstances"]
    version: Literal["2016-11-15"]
    reserved_instances_ids: list[str]
    client_token: NotRequired[str]
    target_configurations: list[ReservedInstancesConfigurationDict]
