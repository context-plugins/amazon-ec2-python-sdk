from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_health import InstanceHealthOrStr


class ActiveInstance(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    spot_instance_request_id: Optional[str] = Field(default=UNSET, alias="SpotInstanceRequestId")
    """The ID of the Spot Instance request."""

    instance_health: Optional[InstanceHealthOrStr] = Field(default=UNSET, alias="InstanceHealth")
    """The health status of the instance. If the status of either the instance status check or the system status check
    is impaired, the health status of the instance is unhealthy. Otherwise, the health status is healthy."""


class ActiveInstanceDict(TypedDict):
    instance_id: NotRequired[str]
    instance_type: NotRequired[str]
    spot_instance_request_id: NotRequired[str]
    instance_health: NotRequired[InstanceHealthOrStr]
