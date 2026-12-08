from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_block_public_access_state import ImageBlockPublicAccessStateOrStr


class DisableImageBlockPublicAccessResult(SdkBaseModel):
    image_block_public_access_state: Optional[ImageBlockPublicAccessStateOrStr] = Field(
        default=UNSET, alias="ImageBlockPublicAccessState"
    )
    """Returns unblocked if the request succeeds; otherwise, it returns an error."""


class DisableImageBlockPublicAccessResultDict(TypedDict):
    image_block_public_access_state: NotRequired[ImageBlockPublicAccessStateOrStr]
