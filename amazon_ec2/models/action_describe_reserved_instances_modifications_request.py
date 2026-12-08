from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeReservedInstancesModificationsRequest(SdkBaseModel):
    action: Literal["DescribeReservedInstancesModifications"] = Field(
        default="DescribeReservedInstancesModifications", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    reserved_instances_modification_ids: Optional[list[str]] = Field(
        default=UNSET, alias="ReservedInstancesModificationIds"
    )
    """IDs for the submitted modification request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. client-token - The idempotency token for the modification request. create-date - The time
    when the modification request was created. effective-date - The time when the modification becomes effective.
    modification-result.reserved-instances-id - The ID for the Reserved Instances created as part of the modification
    request. This ID is only available when the status of the modification is fulfilled.
    modification-result.target-configuration.availability-zone - The Availability Zone for the new Reserved Instances.
    modification-result.target-configuration.availability-zone-id - T"""


class ActionDescribeReservedInstancesModificationsRequestDict(TypedDict):
    action: Literal["DescribeReservedInstancesModifications"]
    version: Literal["2016-11-15"]
    reserved_instances_modification_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
