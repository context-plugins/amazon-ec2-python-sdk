from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelfServicePortalVariantQfajct(str, Enum):
    """Specify whether to enable the self-service portal for the Client VPN endpoint."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


SelfServicePortalVariantQfajctOrStr: TypeAlias = Annotated[
    SelfServicePortalVariantQfajct | str, open_enum_validator(SelfServicePortalVariantQfajct)
]
