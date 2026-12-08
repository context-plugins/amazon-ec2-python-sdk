from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceptReservedInstancesExchangeQuoteResult(SdkBaseModel):
    exchange_id: Optional[str] = Field(default=UNSET, alias="ExchangeId")
    """The ID of the successful exchange."""


class AcceptReservedInstancesExchangeQuoteResultDict(TypedDict):
    exchange_id: NotRequired[str]
