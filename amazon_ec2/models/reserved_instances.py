from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.currency_code_reserved_instances import CurrencyCodeReservedInstancesOrStr
from .enums.instance_tenancy_variant_uswtzl import InstanceTenancyVariantUswtzlOrStr
from .enums.instance_type_variant_bvkdml import InstanceTypeVariantBvkdmlOrStr
from .enums.offering_class_reserved_instances import OfferingClassReservedInstancesOrStr
from .enums.offering_type_variant_lrfedt import OfferingTypeVariantLrfedtOrStr
from .enums.product_description_variant_ttlxai import ProductDescriptionVariantTtlxaiOrStr
from .enums.scope_reserved_instances import ScopeReservedInstancesOrStr
from .enums.state_reserved_instances import StateReservedInstancesOrStr
from .recurring_charge import RecurringCharge, RecurringChargeDict
from .tag_model import TagModel, TagModelDict


class ReservedInstances(SdkBaseModel):
    currency_code: Optional[CurrencyCodeReservedInstancesOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency of the Reserved Instance. It's specified using ISO 4217 standard currency codes. At this time, the
    only supported currency is USD."""

    instance_tenancy: Optional[InstanceTenancyVariantUswtzlOrStr] = Field(default=UNSET, alias="InstanceTenancy")
    """The tenancy of the instance."""

    offering_class: Optional[OfferingClassReservedInstancesOrStr] = Field(default=UNSET, alias="OfferingClass")
    """The offering class of the Reserved Instance."""

    offering_type: Optional[OfferingTypeVariantLrfedtOrStr] = Field(default=UNSET, alias="OfferingType")
    """The Reserved Instance offering type."""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The recurring charge tag assigned to the resource."""

    scope: Optional[ScopeReservedInstancesOrStr] = Field(default=UNSET, alias="Scope")
    """The scope of the Reserved Instance."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the resource."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesId")
    """The ID of the Reserved Instance."""

    instance_type: Optional[InstanceTypeVariantBvkdmlOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type on which the Reserved Instance can be used."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which the Reserved Instance can be used."""

    start: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Start")
    """The date and time the Reserved Instance started."""

    end: Optional[RFC3339DateTime] = Field(default=UNSET, alias="End")
    """The time when the Reserved Instance expires."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration of the Reserved Instance, in seconds."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The usage price of the Reserved Instance, per hour."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The purchase price of the Reserved Instance."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of reservations purchased."""

    product_description: Optional[ProductDescriptionVariantTtlxaiOrStr] = Field(
        default=UNSET, alias="ProductDescription"
    )
    """The Reserved Instance product platform description."""

    state: Optional[StateReservedInstancesOrStr] = Field(default=UNSET, alias="State")
    """The state of the Reserved Instance purchase."""


class ReservedInstancesDict(TypedDict):
    currency_code: NotRequired[CurrencyCodeReservedInstancesOrStr]
    instance_tenancy: NotRequired[InstanceTenancyVariantUswtzlOrStr]
    offering_class: NotRequired[OfferingClassReservedInstancesOrStr]
    offering_type: NotRequired[OfferingTypeVariantLrfedtOrStr]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
    scope: NotRequired[ScopeReservedInstancesOrStr]
    tags: NotRequired[list[TagModelDict]]
    availability_zone_id: NotRequired[str]
    reserved_instances_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantBvkdmlOrStr]
    availability_zone: NotRequired[str]
    start: NotRequired[RFC3339DateTime]
    end: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    usage_price: NotRequired[float]
    fixed_price: NotRequired[float]
    instance_count: NotRequired[int]
    product_description: NotRequired[ProductDescriptionVariantTtlxaiOrStr]
    state: NotRequired[StateReservedInstancesOrStr]
