from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_type_info import InstanceTypeInfo, InstanceTypeInfoDict


class DescribeInstanceTypesResult(SdkBaseModel):
    instance_types: Optional[list[InstanceTypeInfo]] = Field(default=UNSET, alias="InstanceTypes")
    """The instance type."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeInstanceTypesResultDict(TypedDict):
    instance_types: NotRequired[list[InstanceTypeInfoDict]]
    next_token: NotRequired[str]
