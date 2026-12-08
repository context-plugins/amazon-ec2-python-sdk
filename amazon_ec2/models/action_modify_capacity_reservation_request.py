from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.end_date_type_variant_geceun import EndDateTypeVariantGeceunOrStr
from .enums.instance_match_criteria_variant_azjdnc import InstanceMatchCriteriaVariantAzjdncOrStr


class ActionModifyCapacityReservationRequest(SdkBaseModel):
    action: Literal["ModifyCapacityReservation"] = Field(default="ModifyCapacityReservation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances for which to reserve capacity. The number of instances can't be increased or decreased by
    more than 1000 in a single request."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time at which the Capacity Reservation expires. When a Capacity Reservation expires, the reserved
    capacity is released and you can no longer launch instances into it. The Capacity Reservation's state changes to
    expired when it reaches its end date and time. The Capacity Reservation is cancelled within an hour from the
    specified time. For example, if you specify 5/31/2019, 13:30:55, the Capacity Reservation is guaranteed to end
    between 13:30:55 and 14:30:55 on 5/31/2019. You must provide an EndDate value if EndDateType is limited. Omit
    EndDate if EndDateType is unlimited."""

    end_date_type: Optional[EndDateTypeVariantGeceunOrStr] = Field(default=UNSET, alias="EndDateType")
    """Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following
    end types: unlimited - The Capacity Reservation remains active until you explicitly cancel it. Do not provide an
    EndDate value if EndDateType is unlimited. limited - The Capacity Reservation expires automatically at a specified
    date and time. You must provide an EndDate value if EndDateType is limited."""

    accept: Optional[bool] = Field(default=UNSET, alias="Accept")
    """Reserved. Capacity Reservations you have created are accepted by default."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    additional_info: Optional[str] = Field(default=UNSET, alias="AdditionalInfo")
    """Reserved for future use."""

    instance_match_criteria: Optional[InstanceMatchCriteriaVariantAzjdncOrStr] = Field(
        default=UNSET, alias="InstanceMatchCriteria"
    )
    """The matching criteria (instance eligibility) that you want to use in the modified Capacity Reservation. If you
    change the instance eligibility of an existing Capacity Reservation from targeted to open, any running instances
    that match the attributes of the Capacity Reservation, have the CapacityReservationPreference set to open, and are
    not yet running in the Capacity Reservation, will automatically use the modified Capacity Reservation. To modify the
    instance eligibility, the Capacity Reservation must be completely idle (zero usage)."""

    accept_modification_terms: Optional[bool] = Field(default=UNSET, alias="AcceptModificationTerms")
    """Indicates that you accept the modification terms of the quote identified by QuoteId. To apply a quoted
    modification, set this parameter to true."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The new start date for the Capacity Reservation, in the ISO8601 format in the UTC time zone
    (YYYY-MM-DDThh:mm:ss.sssZ). Applies to future-dated Capacity Reservations only. Requires a quote from
    CreateCapacityReservationDateChangeQuote; pass the quote ID in QuoteId with AcceptModificationTerms set to true."""

    quote_id: Optional[str] = Field(default=UNSET, alias="QuoteId")
    """The ID of the quote that describes the modification you want to apply. Generate a quote by using
    CreateCapacityReservationDateChangeQuote. The quote must be in the active state, and each quote can be used only
    once."""


class ActionModifyCapacityReservationRequestDict(TypedDict):
    action: Literal["ModifyCapacityReservation"]
    version: Literal["2016-11-15"]
    capacity_reservation_id: str
    instance_count: NotRequired[int]
    end_date: NotRequired[RFC3339DateTime]
    end_date_type: NotRequired[EndDateTypeVariantGeceunOrStr]
    accept: NotRequired[bool]
    dry_run: NotRequired[bool]
    additional_info: NotRequired[str]
    instance_match_criteria: NotRequired[InstanceMatchCriteriaVariantAzjdncOrStr]
    accept_modification_terms: NotRequired[bool]
    start_date: NotRequired[RFC3339DateTime]
    quote_id: NotRequired[str]
