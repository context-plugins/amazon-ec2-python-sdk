from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayPolicyRuleMetaData(SdkBaseModel):
    meta_data_key: Optional[str] = Field(default=UNSET, alias="MetaDataKey")
    """The key name for the transit gateway policy rule meta data tag."""

    meta_data_value: Optional[str] = Field(default=UNSET, alias="MetaDataValue")
    """The value of the key for the transit gateway policy rule meta data tag."""


class TransitGatewayPolicyRuleMetaDataDict(TypedDict):
    meta_data_key: NotRequired[str]
    meta_data_value: NotRequired[str]
