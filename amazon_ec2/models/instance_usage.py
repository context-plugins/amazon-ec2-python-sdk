from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceUsage(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account that is making use of the Capacity Reservation."""

    used_instance_count: Optional[int] = Field(default=UNSET, alias="UsedInstanceCount")
    """The number of instances the Amazon Web Services account currently has in the Capacity Reservation."""


class InstanceUsageDict(TypedDict):
    account_id: NotRequired[str]
    used_instance_count: NotRequired[int]
