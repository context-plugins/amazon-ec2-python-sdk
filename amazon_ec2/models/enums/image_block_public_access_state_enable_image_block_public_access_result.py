from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageBlockPublicAccessStateEnableImageBlockPublicAccessResult(str, Enum):
    """Returns block-new-sharing if the request succeeds; otherwise, it returns an error."""

    BLOCK_NEW_SHARING = "block-new-sharing"

    __str__ = str.__str__


ImageBlockPublicAccessStateEnableImageBlockPublicAccessResultOrStr: TypeAlias = Annotated[
    ImageBlockPublicAccessStateEnableImageBlockPublicAccessResult | str,
    open_enum_validator(ImageBlockPublicAccessStateEnableImageBlockPublicAccessResult),
]
