from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_format import KeyFormatOrStr
from .enums.key_type import KeyTypeOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateKeyPairRequest(SdkBaseModel):
    key_name: str = Field(alias="KeyName")
    """A unique name for the key pair. Constraints: Up to 255 ASCII characters"""

    key_type: Optional[KeyTypeOrStr] = Field(default=UNSET, alias="KeyType")
    """The type of key pair. Note that ED25519 keys are not supported for Windows instances. Default: rsa"""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the new key pair."""

    key_format: Optional[KeyFormatOrStr] = Field(default=UNSET, alias="KeyFormat")
    """The format of the key pair. Default: pem"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateKeyPairRequestDict(TypedDict):
    key_name: str
    key_type: NotRequired[KeyTypeOrStr]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    key_format: NotRequired[KeyFormatOrStr]
    dry_run: NotRequired[bool]
