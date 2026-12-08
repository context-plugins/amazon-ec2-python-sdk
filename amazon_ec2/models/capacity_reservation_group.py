from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityReservationGroup(SdkBaseModel):
    group_arn: Optional[str] = Field(default=UNSET, alias="GroupArn")
    """The ARN of the resource group."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the resource group."""


class CapacityReservationGroupDict(TypedDict):
    group_arn: NotRequired[str]
    owner_id: NotRequired[str]
