from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_authorization_rule_status import ClientVpnAuthorizationRuleStatus, ClientVpnAuthorizationRuleStatusDict


class RevokeClientVpnIngressResult(SdkBaseModel):
    status: Optional[ClientVpnAuthorizationRuleStatus] = Field(default=UNSET, alias="Status")


class RevokeClientVpnIngressResultDict(TypedDict):
    status: NotRequired[ClientVpnAuthorizationRuleStatusDict]
