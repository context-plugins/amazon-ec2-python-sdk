from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageBlockPublicAccessState(str, Enum):
    """Returns unblocked if the request succeeds; otherwise, it returns an error."""

    UNBLOCKED = "unblocked"

    __str__ = str.__str__


ImageBlockPublicAccessStateOrStr: TypeAlias = Annotated[
    ImageBlockPublicAccessState | str, open_enum_validator(ImageBlockPublicAccessState)
]
