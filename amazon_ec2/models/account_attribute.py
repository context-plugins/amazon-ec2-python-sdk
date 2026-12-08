from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_attribute_value import AccountAttributeValue, AccountAttributeValueDict


class AccountAttribute(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the account attribute."""

    attribute_values: Optional[list[AccountAttributeValue]] = Field(default=UNSET, alias="AttributeValues")
    """The values for the account attribute."""


class AccountAttributeDict(TypedDict):
    attribute_name: NotRequired[str]
    attribute_values: NotRequired[list[AccountAttributeValueDict]]
