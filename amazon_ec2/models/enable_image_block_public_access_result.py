from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_block_public_access_state_enable_image_block_public_access_result import (
    ImageBlockPublicAccessStateEnableImageBlockPublicAccessResultOrStr,
)


class EnableImageBlockPublicAccessResult(SdkBaseModel):
    image_block_public_access_state: Optional[
        ImageBlockPublicAccessStateEnableImageBlockPublicAccessResultOrStr
    ] = Field(default=UNSET, alias="ImageBlockPublicAccessState")
    """Returns block-new-sharing if the request succeeds; otherwise, it returns an error."""


class EnableImageBlockPublicAccessResultDict(TypedDict):
    image_block_public_access_state: NotRequired[ImageBlockPublicAccessStateEnableImageBlockPublicAccessResultOrStr]
