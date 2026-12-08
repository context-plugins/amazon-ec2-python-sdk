from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_by_get_image_block_public_access_state_result import (
    ManagedByGetImageBlockPublicAccessStateResultOrStr,
)


class GetImageBlockPublicAccessStateResult(SdkBaseModel):
    image_block_public_access_state: Optional[str] = Field(default=UNSET, alias="ImageBlockPublicAccessState")
    """The current state of block public access for AMIs at the account level in the specified Amazon Web Services
    Region. Possible values: block-new-sharing - Any attempt to publicly share your AMIs in the specified Region is
    blocked. unblocked - Your AMIs in the specified Region can be publicly shared."""

    managed_by: Optional[ManagedByGetImageBlockPublicAccessStateResultOrStr] = Field(default=UNSET, alias="ManagedBy")
    """The entity that manages the state for block public access for AMIs. Possible values include: account - The state
    is managed by the account. declarative-policy - The state is managed by a declarative policy and can't be modified
    by the account."""


class GetImageBlockPublicAccessStateResultDict(TypedDict):
    image_block_public_access_state: NotRequired[str]
    managed_by: NotRequired[ManagedByGetImageBlockPublicAccessStateResultOrStr]
