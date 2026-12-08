from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BareMetal(str, Enum):
    """Indicates whether bare metal instance types must be included, excluded, or required. To include bare metal
    instance types, specify included. To require only bare metal instance types, specify required. To exclude bare metal
    instance types, specify excluded. Default: excluded"""

    INCLUDED = "included"
    REQUIRED = "required"
    EXCLUDED = "excluded"

    __str__ = str.__str__


BareMetalOrStr: TypeAlias = Annotated[BareMetal | str, open_enum_validator(BareMetal)]
