from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShadowModeVariantTsgfxx(str, Enum):
    """Specifies whether the authorization policy is evaluated in shadow mode. Possible values include: enabled - The
    authorization policy is evaluated and the results are logged, but access is not enforced. disabled - The
    authorization policy is enforced. The default value is disabled."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


ShadowModeVariantTsgfxxOrStr: TypeAlias = Annotated[
    ShadowModeVariantTsgfxx | str, open_enum_validator(ShadowModeVariantTsgfxx)
]
