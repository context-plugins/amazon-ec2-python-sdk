from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.network_type import NetworkTypeOrStr


class AssociatedTargetNetwork(SdkBaseModel):
    network_id: Optional[str] = Field(default=UNSET, alias="NetworkId")
    """The ID of the subnet."""

    network_type: Optional[NetworkTypeOrStr] = Field(default=UNSET, alias="NetworkType")
    """The target network type."""


class AssociatedTargetNetworkDict(TypedDict):
    network_id: NotRequired[str]
    network_type: NotRequired[NetworkTypeOrStr]
