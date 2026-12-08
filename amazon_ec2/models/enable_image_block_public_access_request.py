from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableImageBlockPublicAccessRequest(SdkBaseModel):
    image_block_public_access_state: Literal["block-new-sharing"] = Field(
        default="block-new-sharing", alias="ImageBlockPublicAccessState"
    )
    """Specify block-new-sharing to enable block public access for AMIs at the account level in the specified Region.
    This will block any attempt to publicly share your AMIs in the specified Region."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class EnableImageBlockPublicAccessRequestDict(TypedDict):
    image_block_public_access_state: Literal["block-new-sharing"]
    dry_run: NotRequired[bool]
