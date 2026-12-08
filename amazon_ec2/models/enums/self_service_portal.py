from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelfServicePortal(str, Enum):
    """Specify whether to enable the self-service portal for the Client VPN endpoint. Default Value: enabled"""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


SelfServicePortalOrStr: TypeAlias = Annotated[SelfServicePortal | str, open_enum_validator(SelfServicePortal)]
