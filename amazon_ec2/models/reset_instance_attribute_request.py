from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_variant_gvfcuc import AttributeVariantGvfcucOrStr


class ResetInstanceAttributeRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    attribute: AttributeVariantGvfcucOrStr = Field(alias="Attribute")
    """The attribute to reset. You can only reset the following attributes: kernel | ramdisk | sourceDestCheck."""


class ResetInstanceAttributeRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    instance_id: str
    attribute: AttributeVariantGvfcucOrStr
