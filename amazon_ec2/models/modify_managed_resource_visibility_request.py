from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_visibility_variant_cagary import DefaultVisibilityVariantCagaryOrStr


class ModifyManagedResourceVisibilityRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    default_visibility: DefaultVisibilityVariantCagaryOrStr = Field(alias="DefaultVisibility")
    """The default visibility setting for managed resources. Valid values: hidden | visible."""


class ModifyManagedResourceVisibilityRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    default_visibility: DefaultVisibilityVariantCagaryOrStr
