from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_reserved_instances_offering import CurrencyCodeReservedInstancesOfferingOrStr
from .enums.instance_tenancy_variant_uswtzl import InstanceTenancyVariantUswtzlOrStr
from .enums.instance_type_variant_bvkdml import InstanceTypeVariantBvkdmlOrStr
from .enums.offering_class_reserved_instances_offering import OfferingClassReservedInstancesOfferingOrStr
from .enums.offering_type_variant_lrfedt import OfferingTypeVariantLrfedtOrStr
from .enums.product_description_variant_ttlxai import ProductDescriptionVariantTtlxaiOrStr
from .enums.scope_reserved_instances_offering import ScopeReservedInstancesOfferingOrStr
from .pricing_detail import PricingDetail, PricingDetailDict
from .recurring_charge import RecurringCharge, RecurringChargeDict


class ReservedInstancesOffering(SdkBaseModel):
    currency_code: Optional[CurrencyCodeReservedInstancesOfferingOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency of the Reserved Instance offering you are purchasing. It's specified using ISO 4217 standard
    currency codes. At this time, the only supported currency is USD."""

    instance_tenancy: Optional[InstanceTenancyVariantUswtzlOrStr] = Field(default=UNSET, alias="InstanceTenancy")
    """The tenancy of the instance."""

    marketplace: Optional[bool] = Field(default=UNSET, alias="Marketplace")
    """Indicates whether the offering is available through the Reserved Instance Marketplace (resale) or Amazon Web
    Services. If it's a Reserved Instance Marketplace offering, this is true."""

    offering_class: Optional[OfferingClassReservedInstancesOfferingOrStr] = Field(default=UNSET, alias="OfferingClass")
    """If convertible it can be exchanged for Reserved Instances of the same or higher monetary value, with different
    configurations. If standard, it is not possible to perform an exchange."""

    offering_type: Optional[OfferingTypeVariantLrfedtOrStr] = Field(default=UNSET, alias="OfferingType")
    """The Reserved Instance offering type."""

    pricing_details: Optional[list[PricingDetail]] = Field(default=UNSET, alias="PricingDetails")
    """The pricing details of the Reserved Instance offering."""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The recurring charge tag assigned to the resource."""

    scope: Optional[ScopeReservedInstancesOfferingOrStr] = Field(default=UNSET, alias="Scope")
    """Whether the Reserved Instance is applied to instances in a Region or an Availability Zone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    reserved_instances_offering_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesOfferingId")
    """The ID of the Reserved Instance offering. This is the offering ID used in GetReservedInstancesExchangeQuote to
    confirm that an exchange can be made."""

    instance_type: Optional[InstanceTypeVariantBvkdmlOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type on which the Reserved Instance can be used."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which the Reserved Instance can be used."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration of the Reserved Instance, in seconds."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The usage price of the Reserved Instance, per hour."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The purchase price of the Reserved Instance."""

    product_description: Optional[ProductDescriptionVariantTtlxaiOrStr] = Field(
        default=UNSET, alias="ProductDescription"
    )
    """The Reserved Instance product platform description."""


class ReservedInstancesOfferingDict(TypedDict):
    currency_code: NotRequired[CurrencyCodeReservedInstancesOfferingOrStr]
    instance_tenancy: NotRequired[InstanceTenancyVariantUswtzlOrStr]
    marketplace: NotRequired[bool]
    offering_class: NotRequired[OfferingClassReservedInstancesOfferingOrStr]
    offering_type: NotRequired[OfferingTypeVariantLrfedtOrStr]
    pricing_details: NotRequired[list[PricingDetailDict]]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
    scope: NotRequired[ScopeReservedInstancesOfferingOrStr]
    availability_zone_id: NotRequired[str]
    reserved_instances_offering_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantBvkdmlOrStr]
    availability_zone: NotRequired[str]
    duration: NotRequired[int]
    usage_price: NotRequired[float]
    fixed_price: NotRequired[float]
    product_description: NotRequired[ProductDescriptionVariantTtlxaiOrStr]
