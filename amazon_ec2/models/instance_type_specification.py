from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_type_item import InstanceTypeItem, InstanceTypeItemDict


class InstanceTypeSpecification(SdkBaseModel):
    supported_instance_types: Optional[list[InstanceTypeItem]] = Field(default=UNSET, alias="SupportedInstanceTypes")
    """The instance types that the AMI supports."""

    unsupported_instance_types: Optional[list[InstanceTypeItem]] = Field(
        default=UNSET, alias="UnsupportedInstanceTypes"
    )
    """The instance types that the AMI does not support."""


class InstanceTypeSpecificationDict(TypedDict):
    supported_instance_types: NotRequired[list[InstanceTypeItemDict]]
    unsupported_instance_types: NotRequired[list[InstanceTypeItemDict]]
