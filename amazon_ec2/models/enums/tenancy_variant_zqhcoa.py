from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyVariantZqhcoa(str, Enum):
    """Indicates the tenancy of the Capacity Reservation Fleet. All Capacity Reservations in the Fleet inherit this
    tenancy. The Capacity Reservation Fleet can have one of the following tenancy settings: default - The Capacity
    Reservation Fleet is created on hardware that is shared with other Amazon Web Services accounts. dedicated - The
    Capacity Reservations are created on single-tenant hardware that is dedicated to a single Amazon Web Services
    account."""

    DEFAULT = "default"

    __str__ = str.__str__


TenancyVariantZqhcoaOrStr: TypeAlias = Annotated[TenancyVariantZqhcoa | str, open_enum_validator(TenancyVariantZqhcoa)]
