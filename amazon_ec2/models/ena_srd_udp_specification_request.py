from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnaSrdUdpSpecificationRequest(SdkBaseModel):
    ena_srd_udp_enabled: Optional[bool] = Field(default=UNSET, alias="EnaSrdUdpEnabled")
    """Indicates whether UDP traffic uses ENA Express for your instance. To ensure that UDP traffic can use ENA Express
    when you launch an instance, you must also set EnaSrdEnabled in the EnaSrdSpecificationRequest to true."""


class EnaSrdUdpSpecificationRequestDict(TypedDict):
    ena_srd_udp_enabled: NotRequired[bool]
