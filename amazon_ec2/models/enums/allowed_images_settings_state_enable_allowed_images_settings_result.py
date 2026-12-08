from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedImagesSettingsStateEnableAllowedImagesSettingsResult(str, Enum):
    """Returns enabled or audit-mode if the request succeeds; otherwise, it returns an error."""

    ENABLED = "enabled"
    AUDIT_MODE = "audit-mode"

    __str__ = str.__str__


AllowedImagesSettingsStateEnableAllowedImagesSettingsResultOrStr: TypeAlias = Annotated[
    AllowedImagesSettingsStateEnableAllowedImagesSettingsResult | str,
    open_enum_validator(AllowedImagesSettingsStateEnableAllowedImagesSettingsResult),
]
