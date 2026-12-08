from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modification_reservation_update import ModificationReservationUpdate, ModificationReservationUpdateDict


class ModificationTerms(SdkBaseModel):
    reservation_update: Optional[ModificationReservationUpdate] = Field(default=UNSET, alias="ReservationUpdate")


class ModificationTermsDict(TypedDict):
    reservation_update: NotRequired[ModificationReservationUpdateDict]
