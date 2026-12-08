from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_attribute import AccountAttribute, AccountAttributeDict


class DescribeAccountAttributesResult(SdkBaseModel):
    account_attributes: Optional[list[AccountAttribute]] = Field(default=UNSET, alias="AccountAttributes")
    """Information about the account attributes."""


class DescribeAccountAttributesResultDict(TypedDict):
    account_attributes: NotRequired[list[AccountAttributeDict]]
