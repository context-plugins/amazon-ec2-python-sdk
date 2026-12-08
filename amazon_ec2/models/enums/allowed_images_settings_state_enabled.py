from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedImagesSettingsStateEnabled(str, Enum):
    """Specify enabled to apply the image criteria specified by the Allowed AMIs settings. Specify audit-mode so that
    you can check which AMIs will be allowed or not allowed by the image criteria."""

    ENABLED = "enabled"
    AUDIT_MODE = "audit-mode"

    __str__ = str.__str__


AllowedImagesSettingsStateEnabledOrStr: TypeAlias = Annotated[
    AllowedImagesSettingsStateEnabled | str, open_enum_validator(AllowedImagesSettingsStateEnabled)
]
