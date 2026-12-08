from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rir import RirOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateIpamInternetRegistryAssociationRequest(SdkBaseModel):
    action: Literal["CreateIpamInternetRegistryAssociation"] = Field(
        default="CreateIpamInternetRegistryAssociation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """The ID of the IPAM to associate with the internet registry."""

    rir: RirOrStr = Field(alias="Rir")
    """The Regional Internet Registry to associate with. Possible values: ripe - RIPE NCC (Europe, the Middle East, and
    Central Asia). apnic - APNIC (Asia Pacific). arin - ARIN (North America). lacnic - LACNIC (Latin America and the
    Caribbean)."""

    organization_handle: str = Field(alias="OrganizationHandle")
    """The organization handle at the internet registry (for example, a RIPE NCC organization ID or ARIN Org ID)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the internet registry association."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the internet registry association."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, the operation ignores the request, but does not return an error."""


class ActionCreateIpamInternetRegistryAssociationRequestDict(TypedDict):
    action: Literal["CreateIpamInternetRegistryAssociation"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_id: str
    rir: RirOrStr
    organization_handle: str
    description: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
