from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpTokensEnforcedNopreference(str, Enum):
    """Specifies whether to enforce the requirement of IMDSv2 on an instance at the time of launch. When enforcement is
    enabled, the instance can't launch unless IMDSv2 (HttpTokens) is set to required. For more information, see Enforce
    IMDSv2 at the account level in the Amazon EC2 User Guide."""

    DISABLED = "disabled"
    ENABLED = "enabled"
    NO_PREFERENCE = "no-preference"

    __str__ = str.__str__


HttpTokensEnforcedNopreferenceOrStr: TypeAlias = Annotated[
    HttpTokensEnforcedNopreference | str, open_enum_validator(HttpTokensEnforcedNopreference)
]
