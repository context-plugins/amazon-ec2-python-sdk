from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RirIpamInternetRegistryAssociation(str, Enum):
    """The Regional Internet Registry. Possible values: ripe - RIPE NCC (Europe, the Middle East, and Central Asia).
    apnic - APNIC (Asia Pacific). arin - ARIN (North America). lacnic - LACNIC (Latin America and the Caribbean)."""

    RIPE = "ripe"
    APNIC = "apnic"
    ARIN = "arin"
    LACNIC = "lacnic"
    NICBR = "nicbr"

    __str__ = str.__str__


RirIpamInternetRegistryAssociationOrStr: TypeAlias = Annotated[
    RirIpamInternetRegistryAssociation | str, open_enum_validator(RirIpamInternetRegistryAssociation)
]
