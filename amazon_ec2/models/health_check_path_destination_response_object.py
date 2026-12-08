from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HealthCheckPathDestinationResponseObject(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet for the destination."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupId")
    """The ID of the security group for the destination."""


class HealthCheckPathDestinationResponseObjectDict(TypedDict):
    subnet_id: NotRequired[str]
    security_group_id: NotRequired[str]
