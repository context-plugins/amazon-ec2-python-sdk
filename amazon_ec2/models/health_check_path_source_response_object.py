from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HealthCheckPathSourceResponseObject(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet for the source."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupId")
    """The ID of the security group for the source."""


class HealthCheckPathSourceResponseObjectDict(TypedDict):
    subnet_id: NotRequired[str]
    security_group_id: NotRequired[str]
