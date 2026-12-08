from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShadowMode(str, Enum):
    """Specifies whether the authorization policy is evaluated in shadow mode. Possible values include: enabled - The
    authorization policy is evaluated and the results are logged, but access is not enforced. disabled - The
    authorization policy is enforced."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


ShadowModeOrStr: TypeAlias = Annotated[ShadowMode | str, open_enum_validator(ShadowMode)]
