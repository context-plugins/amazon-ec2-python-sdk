from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment_ena_srd_udp_specification import AttachmentEnaSrdUdpSpecification, AttachmentEnaSrdUdpSpecificationDict


class AttachmentEnaSrdSpecification(SdkBaseModel):
    ena_srd_enabled: Optional[bool] = Field(default=UNSET, alias="EnaSrdEnabled")
    """Indicates whether ENA Express is enabled for the network interface."""

    ena_srd_udp_specification: Optional[AttachmentEnaSrdUdpSpecification] = Field(
        default=UNSET, alias="EnaSrdUdpSpecification"
    )


class AttachmentEnaSrdSpecificationDict(TypedDict):
    ena_srd_enabled: NotRequired[bool]
    ena_srd_udp_specification: NotRequired[AttachmentEnaSrdUdpSpecificationDict]
