from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancySpotPlacement(str, Enum):
    """The tenancy of the instance (if the instance is running in a VPC). An instance with a tenancy of dedicated runs
    on single-tenant hardware. The host tenancy is not supported for Spot Instances."""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


TenancySpotPlacementOrStr: TypeAlias = Annotated[TenancySpotPlacement | str, open_enum_validator(TenancySpotPlacement)]
