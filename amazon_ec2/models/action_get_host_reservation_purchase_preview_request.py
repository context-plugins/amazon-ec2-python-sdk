from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetHostReservationPurchasePreviewRequest(SdkBaseModel):
    action: Literal["GetHostReservationPurchasePreview"] = Field(
        default="GetHostReservationPurchasePreview", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    host_id_set: list[str] = Field(alias="HostIdSet")
    """The IDs of the Dedicated Hosts with which the reservation is associated."""

    offering_id: str = Field(alias="OfferingId")
    """The offering ID of the reservation."""


class ActionGetHostReservationPurchasePreviewRequestDict(TypedDict):
    action: Literal["GetHostReservationPurchasePreview"]
    version: Literal["2016-11-15"]
    host_id_set: list[str]
    offering_id: str
