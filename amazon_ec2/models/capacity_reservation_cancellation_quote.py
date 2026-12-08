from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cancellation_terms import CancellationTerms, CancellationTermsDict
from .capacity_reservation_configuration import CapacityReservationConfiguration, CapacityReservationConfigurationDict
from .enums.quote_state import QuoteStateOrStr
from .tag_model import TagModel, TagModelDict


class CapacityReservationCancellationQuote(SdkBaseModel):
    capacity_reservation_cancellation_quote_id: Optional[str] = Field(
        default=UNSET, alias="CapacityReservationCancellationQuoteId"
    )
    """The ID of the cancellation quote."""

    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation associated with the cancellation quote."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time at which the cancellation quote was created."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The date and time at which the cancellation quote expires."""

    quote_state: Optional[QuoteStateOrStr] = Field(default=UNSET, alias="QuoteState")
    """The state of the cancellation quote. Possible values include pending, active, and expired."""

    current_configuration: Optional[CapacityReservationConfiguration] = Field(
        default=UNSET, alias="CurrentConfiguration"
    )
    cancellation_terms: Optional[list[CancellationTerms]] = Field(default=UNSET, alias="CancellationTerms")
    """The cancellation terms associated with the quote, including the fee type and charge details."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the cancellation quote."""


class CapacityReservationCancellationQuoteDict(TypedDict):
    capacity_reservation_cancellation_quote_id: NotRequired[str]
    capacity_reservation_id: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    expiration_time: NotRequired[RFC3339DateTime]
    quote_state: NotRequired[QuoteStateOrStr]
    current_configuration: NotRequired[CapacityReservationConfigurationDict]
    cancellation_terms: NotRequired[list[CancellationTermsDict]]
    tags: NotRequired[list[TagModelDict]]
