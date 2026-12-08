from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetHostReservationPurchasePreviewRequest(SdkBaseModel):
    host_id_set: list[str] = Field(alias="HostIdSet")
    """The IDs of the Dedicated Hosts with which the reservation is associated."""

    offering_id: str = Field(alias="OfferingId")
    """The offering ID of the reservation."""


class GetHostReservationPurchasePreviewRequestDict(TypedDict):
    host_id_set: list[str]
    offering_id: str
