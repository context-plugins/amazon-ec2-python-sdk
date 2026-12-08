from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_variant_zahtdq import InstanceTypeVariantZahtdqOrStr
from .enums.location_type_instance_type_offering import LocationTypeInstanceTypeOfferingOrStr


class InstanceTypeOffering(SdkBaseModel):
    instance_type: Optional[InstanceTypeVariantZahtdqOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type. For more information, see Instance types in the Amazon EC2 User Guide."""

    location_type: Optional[LocationTypeInstanceTypeOfferingOrStr] = Field(default=UNSET, alias="LocationType")
    """The location type."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The identifier for the location. This depends on the location type. For example, if the location type is region,
    the location is the Region code (for example, us-east-2.)"""


class InstanceTypeOfferingDict(TypedDict):
    instance_type: NotRequired[InstanceTypeVariantZahtdqOrStr]
    location_type: NotRequired[LocationTypeInstanceTypeOfferingOrStr]
    location: NotRequired[str]
