from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registered_instance import RegisteredInstance, RegisteredInstanceDict


class DescribeInstanceSqlHaStatesResult(SdkBaseModel):
    instances: Optional[list[RegisteredInstance]] = Field(default=UNSET, alias="Instances")
    """Information about the SQL Server High Availability instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeInstanceSqlHaStatesResultDict(TypedDict):
    instances: NotRequired[list[RegisteredInstanceDict]]
    next_token: NotRequired[str]
