from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplianceModeSupportVariantVsasqk(str, Enum):
    """Enable or disable support for appliance mode. If enabled, a traffic flow between a source and destination uses
    the same Availability Zone for the VPC attachment for the lifetime of that flow. The default is disable."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


ApplianceModeSupportVariantVsasqkOrStr: TypeAlias = Annotated[
    ApplianceModeSupportVariantVsasqk | str, open_enum_validator(ApplianceModeSupportVariantVsasqk)
]
