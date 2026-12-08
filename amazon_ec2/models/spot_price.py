from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_type_variant_zyktke import InstanceTypeVariantZyktkeOrStr
from .enums.product_description_spot_price import ProductDescriptionSpotPriceOrStr


class SpotPrice(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    instance_type: Optional[InstanceTypeVariantZyktkeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    product_description: Optional[ProductDescriptionSpotPriceOrStr] = Field(default=UNSET, alias="ProductDescription")
    """A general description of the AMI."""

    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your instances will be interrupted more frequently than if you
    do not specify this parameter."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The date and time the request was created, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ)."""


class SpotPriceDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    product_description: NotRequired[ProductDescriptionSpotPriceOrStr]
    spot_price: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
