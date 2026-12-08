from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProvisionedBandwidth(SdkBaseModel):
    provision_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ProvisionTime")
    """Reserved."""

    provisioned: Optional[str] = Field(default=UNSET, alias="Provisioned")
    """Reserved."""

    request_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RequestTime")
    """Reserved."""

    requested: Optional[str] = Field(default=UNSET, alias="Requested")
    """Reserved."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Reserved."""


class ProvisionedBandwidthDict(TypedDict):
    provision_time: NotRequired[RFC3339DateTime]
    provisioned: NotRequired[str]
    request_time: NotRequired[RFC3339DateTime]
    requested: NotRequired[str]
    status: NotRequired[str]
