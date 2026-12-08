from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payer_responsibility_type import PayerResponsibilityTypeOrStr
from .enums.scope_payer_responsibility_entry import ScopePayerResponsibilityEntryOrStr


class PayerResponsibilityEntry(SdkBaseModel):
    scope: Optional[ScopePayerResponsibilityEntryOrStr] = Field(default=UNSET, alias="Scope")
    """The scope of usage/charges."""

    payer_responsibility_type: Optional[PayerResponsibilityTypeOrStr] = Field(
        default=UNSET, alias="PayerResponsibilityType"
    )
    """The Amazon Web Services account to which the usage is charged."""


class PayerResponsibilityEntryDict(TypedDict):
    scope: NotRequired[ScopePayerResponsibilityEntryOrStr]
    payer_responsibility_type: NotRequired[PayerResponsibilityTypeOrStr]
