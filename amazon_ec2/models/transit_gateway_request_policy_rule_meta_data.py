from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayRequestPolicyRuleMetaData(SdkBaseModel):
    meta_data_key: Optional[str] = Field(default=UNSET, alias="MetaDataKey")
    """The key of the metadata pair for the policy rule."""

    meta_data_value: Optional[str] = Field(default=UNSET, alias="MetaDataValue")
    """The value of the metadata pair for the policy rule."""


class TransitGatewayRequestPolicyRuleMetaDataDict(TypedDict):
    meta_data_key: NotRequired[str]
    meta_data_value: NotRequired[str]
