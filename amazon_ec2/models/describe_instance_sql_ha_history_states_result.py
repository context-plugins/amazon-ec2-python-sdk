from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registered_instance import RegisteredInstance, RegisteredInstanceDict


class DescribeInstanceSqlHaHistoryStatesResult(SdkBaseModel):
    instances: Optional[list[RegisteredInstance]] = Field(default=UNSET, alias="Instances")
    """Information about the historical SQL Server High Availability states of the SQL Server High Availability
    instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeInstanceSqlHaHistoryStatesResultDict(TypedDict):
    instances: NotRequired[list[RegisteredInstanceDict]]
    next_token: NotRequired[str]
