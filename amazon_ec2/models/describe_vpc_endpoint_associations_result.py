from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_endpoint_association import VpcEndpointAssociation, VpcEndpointAssociationDict


class DescribeVpcEndpointAssociationsResult(SdkBaseModel):
    vpc_endpoint_associations: Optional[list[VpcEndpointAssociation]] = Field(
        default=UNSET, alias="VpcEndpointAssociations"
    )
    """Details of the endpoint associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token."""


class DescribeVpcEndpointAssociationsResultDict(TypedDict):
    vpc_endpoint_associations: NotRequired[list[VpcEndpointAssociationDict]]
    next_token: NotRequired[str]
