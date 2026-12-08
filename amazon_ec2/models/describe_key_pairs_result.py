from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_pair_info import KeyPairInfo, KeyPairInfoDict


class DescribeKeyPairsResult(SdkBaseModel):
    key_pairs: Optional[list[KeyPairInfo]] = Field(default=UNSET, alias="KeyPairs")
    """Information about the key pairs."""


class DescribeKeyPairsResultDict(TypedDict):
    key_pairs: NotRequired[list[KeyPairInfoDict]]
