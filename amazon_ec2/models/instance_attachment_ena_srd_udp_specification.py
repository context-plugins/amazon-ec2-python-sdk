from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceAttachmentEnaSrdUdpSpecification(SdkBaseModel):
    ena_srd_udp_enabled: Optional[bool] = Field(default=UNSET, alias="EnaSrdUdpEnabled")
    """Indicates whether UDP traffic to and from the instance uses ENA Express. To specify this setting, you must first
    enable ENA Express."""


class InstanceAttachmentEnaSrdUdpSpecificationDict(TypedDict):
    ena_srd_udp_enabled: NotRequired[bool]
