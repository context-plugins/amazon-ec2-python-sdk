from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HostInstance(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of instance that is running on the Dedicated Host."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type (for example, m3.medium) of the running instance."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the instance."""


class HostInstanceDict(TypedDict):
    instance_id: NotRequired[str]
    instance_type: NotRequired[str]
    owner_id: NotRequired[str]
