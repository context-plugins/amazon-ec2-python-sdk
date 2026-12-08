from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_format_get_instance_tpm_ek_pub_result import KeyFormatGetInstanceTpmEkPubResultOrStr
from .enums.key_type_get_instance_tpm_ek_pub_result import KeyTypeGetInstanceTpmEkPubResultOrStr


class GetInstanceTpmEkPubResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    key_type: Optional[KeyTypeGetInstanceTpmEkPubResultOrStr] = Field(default=UNSET, alias="KeyType")
    """The public endorsement key type."""

    key_format: Optional[KeyFormatGetInstanceTpmEkPubResultOrStr] = Field(default=UNSET, alias="KeyFormat")
    """The public endorsement key format."""

    key_value: Optional[str] = Field(default=UNSET, alias="KeyValue")
    """The public endorsement key material."""


class GetInstanceTpmEkPubResultDict(TypedDict):
    instance_id: NotRequired[str]
    key_type: NotRequired[KeyTypeGetInstanceTpmEkPubResultOrStr]
    key_format: NotRequired[KeyFormatGetInstanceTpmEkPubResultOrStr]
    key_value: NotRequired[str]
