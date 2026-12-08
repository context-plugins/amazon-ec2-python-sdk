from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpTokensEnforced(str, Enum):
    """Indicates whether to enforce the requirement of IMDSv2 on an instance at the time of launch. When enforcement is
    enabled, the instance can't launch unless IMDSv2 (HttpTokens) is set to required."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpTokensEnforcedOrStr: TypeAlias = Annotated[HttpTokensEnforced | str, open_enum_validator(HttpTokensEnforced)]
