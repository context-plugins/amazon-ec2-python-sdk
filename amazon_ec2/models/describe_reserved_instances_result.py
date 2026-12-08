from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances import ReservedInstances, ReservedInstancesDict


class DescribeReservedInstancesResult(SdkBaseModel):
    reserved_instances: Optional[list[ReservedInstances]] = Field(default=UNSET, alias="ReservedInstances")
    """A list of Reserved Instances."""


class DescribeReservedInstancesResultDict(TypedDict):
    reserved_instances: NotRequired[list[ReservedInstancesDict]]
