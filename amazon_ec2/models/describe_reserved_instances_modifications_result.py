from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances_modification import ReservedInstancesModification, ReservedInstancesModificationDict


class DescribeReservedInstancesModificationsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    reserved_instances_modifications: Optional[list[ReservedInstancesModification]] = Field(
        default=UNSET, alias="ReservedInstancesModifications"
    )
    """The Reserved Instance modification information."""


class DescribeReservedInstancesModificationsResultDict(TypedDict):
    next_token: NotRequired[str]
    reserved_instances_modifications: NotRequired[list[ReservedInstancesModificationDict]]
