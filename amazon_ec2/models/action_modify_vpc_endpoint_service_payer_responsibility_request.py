from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyVpcEndpointServicePayerResponsibilityRequest(SdkBaseModel):
    action: Literal["ModifyVpcEndpointServicePayerResponsibility"] = Field(
        default="ModifyVpcEndpointServicePayerResponsibility", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: str = Field(alias="ServiceId")
    """The ID of the service."""

    payer_responsibility: Literal["ServiceOwner"] = Field(default="ServiceOwner", alias="PayerResponsibility")
    """The entity that is responsible for the endpoint costs. The default is the endpoint owner. If you set the payer
    responsibility to the service owner, you cannot set it back to the endpoint owner."""


class ActionModifyVpcEndpointServicePayerResponsibilityRequestDict(TypedDict):
    action: Literal["ModifyVpcEndpointServicePayerResponsibility"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: str
    payer_responsibility: Literal["ServiceOwner"]
