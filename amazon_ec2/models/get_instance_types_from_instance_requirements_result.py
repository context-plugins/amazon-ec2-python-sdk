from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_type_info_from_instance_requirements import (
    InstanceTypeInfoFromInstanceRequirements,
    InstanceTypeInfoFromInstanceRequirementsDict,
)


class GetInstanceTypesFromInstanceRequirementsResult(SdkBaseModel):
    instance_types: Optional[list[InstanceTypeInfoFromInstanceRequirements]] = Field(
        default=UNSET, alias="InstanceTypes"
    )
    """The instance types with the specified instance attributes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class GetInstanceTypesFromInstanceRequirementsResultDict(TypedDict):
    instance_types: NotRequired[list[InstanceTypeInfoFromInstanceRequirementsDict]]
    next_token: NotRequired[str]
