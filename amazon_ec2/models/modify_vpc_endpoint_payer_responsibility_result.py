from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payer_responsibility_entry import PayerResponsibilityEntry, PayerResponsibilityEntryDict


class ModifyVpcEndpointPayerResponsibilityResult(SdkBaseModel):
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The ID of the VPC endpoint."""

    payer_responsibilities: Optional[list[PayerResponsibilityEntry]] = Field(
        default=UNSET, alias="PayerResponsibilities"
    )
    """The payer responsibility settings for the VPC endpoint."""


class ModifyVpcEndpointPayerResponsibilityResultDict(TypedDict):
    vpc_endpoint_id: NotRequired[str]
    payer_responsibilities: NotRequired[list[PayerResponsibilityEntryDict]]
