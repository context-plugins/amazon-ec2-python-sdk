from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.quote_state_capacity_reservation_modification_quote import (
    QuoteStateCapacityReservationModificationQuoteOrStr,
)
from .modification_quote_current_configuration import (
    ModificationQuoteCurrentConfiguration,
    ModificationQuoteCurrentConfigurationDict,
)
from .modification_terms import ModificationTerms, ModificationTermsDict
from .tag_model import TagModel, TagModelDict


class CapacityReservationModificationQuote(SdkBaseModel):
    capacity_reservation_modification_quote_id: Optional[str] = Field(
        default=UNSET, alias="CapacityReservationModificationQuoteId"
    )
    """The ID of the modification quote."""

    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation associated with the modification quote."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time at which the modification quote was created."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The date and time at which the modification quote expires."""

    quote_state: Optional[QuoteStateCapacityReservationModificationQuoteOrStr] = Field(
        default=UNSET, alias="QuoteState"
    )
    """The state of the modification quote itself. Possible values are: active - The quote can still be used. expired -
    The quote can no longer be used. A quote becomes expired at its expirationTime."""

    current_configuration: Optional[ModificationQuoteCurrentConfiguration] = Field(
        default=UNSET, alias="CurrentConfiguration"
    )
    modification_terms: Optional[ModificationTerms] = Field(default=UNSET, alias="ModificationTerms")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the modification quote."""


class CapacityReservationModificationQuoteDict(TypedDict):
    capacity_reservation_modification_quote_id: NotRequired[str]
    capacity_reservation_id: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    expiration_time: NotRequired[RFC3339DateTime]
    quote_state: NotRequired[QuoteStateCapacityReservationModificationQuoteOrStr]
    current_configuration: NotRequired[ModificationQuoteCurrentConfigurationDict]
    modification_terms: NotRequired[ModificationTermsDict]
    tags: NotRequired[list[TagModelDict]]
