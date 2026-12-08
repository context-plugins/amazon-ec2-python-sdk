from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reservation_value import ReservationValue, ReservationValueDict
from .reserved_instance_reservation_value import ReservedInstanceReservationValue, ReservedInstanceReservationValueDict
from .target_reservation_value import TargetReservationValue, TargetReservationValueDict


class GetReservedInstancesExchangeQuoteResult(SdkBaseModel):
    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency of the transaction."""

    is_valid_exchange: Optional[bool] = Field(default=UNSET, alias="IsValidExchange")
    """If true, the exchange is valid. If false, the exchange cannot be completed."""

    output_reserved_instances_will_expire_at: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="OutputReservedInstancesWillExpireAt"
    )
    """The new end date of the reservation term."""

    payment_due: Optional[str] = Field(default=UNSET, alias="PaymentDue")
    """The total true upfront charge for the exchange."""

    reserved_instance_value_rollup: Optional[ReservationValue] = Field(
        default=UNSET, alias="ReservedInstanceValueRollup"
    )
    reserved_instance_value_set: Optional[list[ReservedInstanceReservationValue]] = Field(
        default=UNSET, alias="ReservedInstanceValueSet"
    )
    """The configuration of your Convertible Reserved Instances."""

    target_configuration_value_rollup: Optional[ReservationValue] = Field(
        default=UNSET, alias="TargetConfigurationValueRollup"
    )
    target_configuration_value_set: Optional[list[TargetReservationValue]] = Field(
        default=UNSET, alias="TargetConfigurationValueSet"
    )
    """The values of the target Convertible Reserved Instances."""

    validation_failure_reason: Optional[str] = Field(default=UNSET, alias="ValidationFailureReason")
    """Describes the reason why the exchange cannot be completed."""


class GetReservedInstancesExchangeQuoteResultDict(TypedDict):
    currency_code: NotRequired[str]
    is_valid_exchange: NotRequired[bool]
    output_reserved_instances_will_expire_at: NotRequired[RFC3339DateTime]
    payment_due: NotRequired[str]
    reserved_instance_value_rollup: NotRequired[ReservationValueDict]
    reserved_instance_value_set: NotRequired[list[ReservedInstanceReservationValueDict]]
    target_configuration_value_rollup: NotRequired[ReservationValueDict]
    target_configuration_value_set: NotRequired[list[TargetReservationValueDict]]
    validation_failure_reason: NotRequired[str]
