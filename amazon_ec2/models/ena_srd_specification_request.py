from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ena_srd_udp_specification_request import EnaSrdUdpSpecificationRequest, EnaSrdUdpSpecificationRequestDict


class EnaSrdSpecificationRequest(SdkBaseModel):
    ena_srd_enabled: Optional[bool] = Field(default=UNSET, alias="EnaSrdEnabled")
    """Specifies whether ENA Express is enabled for the network interface when you launch an instance."""

    ena_srd_udp_specification: Optional[EnaSrdUdpSpecificationRequest] = Field(
        default=UNSET, alias="EnaSrdUdpSpecification"
    )


class EnaSrdSpecificationRequestDict(TypedDict):
    ena_srd_enabled: NotRequired[bool]
    ena_srd_udp_specification: NotRequired[EnaSrdUdpSpecificationRequestDict]
