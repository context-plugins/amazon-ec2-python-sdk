from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedImagesSettingsState(str, Enum):
    """Returns disabled if the request succeeds; otherwise, it returns an error."""

    DISABLED = "disabled"

    __str__ = str.__str__


AllowedImagesSettingsStateOrStr: TypeAlias = Annotated[
    AllowedImagesSettingsState | str, open_enum_validator(AllowedImagesSettingsState)
]
