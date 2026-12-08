from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payer_responsibility_vpcendpointaccount import PayerResponsibilityVpcendpointaccountOrStr
from .enums.scope_vpcendpointcharges import ScopeVpcendpointchargesOrStr


class ActionModifyVpcEndpointPayerResponsibilityRequest(SdkBaseModel):
    action: Literal["ModifyVpcEndpointPayerResponsibility"] = Field(
        default="ModifyVpcEndpointPayerResponsibility", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the VPC endpoint service."""

    vpc_endpoint_id: str = Field(alias="VpcEndpointId")
    """The ID of the VPC endpoint."""

    payer_responsibility: PayerResponsibilityVpcendpointaccountOrStr = Field(alias="PayerResponsibility")
    """The Amazon Web Services account to which the usage of VPC endpoint is charged."""

    scope: ScopeVpcendpointchargesOrStr = Field(alias="Scope")
    """The scope of usage/charges for which the billing account is being modified."""


class ActionModifyVpcEndpointPayerResponsibilityRequestDict(TypedDict):
    action: Literal["ModifyVpcEndpointPayerResponsibility"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: NotRequired[str]
    vpc_endpoint_id: str
    payer_responsibility: PayerResponsibilityVpcendpointaccountOrStr
    scope: ScopeVpcendpointchargesOrStr
