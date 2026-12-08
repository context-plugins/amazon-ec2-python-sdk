from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_attachment_ena_srd_udp_specification import (
    InstanceAttachmentEnaSrdUdpSpecification,
    InstanceAttachmentEnaSrdUdpSpecificationDict,
)


class InstanceAttachmentEnaSrdSpecification(SdkBaseModel):
    ena_srd_enabled: Optional[bool] = Field(default=UNSET, alias="EnaSrdEnabled")
    """Indicates whether ENA Express is enabled for the network interface."""

    ena_srd_udp_specification: Optional[InstanceAttachmentEnaSrdUdpSpecification] = Field(
        default=UNSET, alias="EnaSrdUdpSpecification"
    )


class InstanceAttachmentEnaSrdSpecificationDict(TypedDict):
    ena_srd_enabled: NotRequired[bool]
    ena_srd_udp_specification: NotRequired[InstanceAttachmentEnaSrdUdpSpecificationDict]
