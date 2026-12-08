from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rir_ipam_internet_registry_association import RirIpamInternetRegistryAssociationOrStr
from .enums.state_amazon_elastic_compute_cloud_ipam_internet_registry_association_api import (
    StateAmazonElasticComputeCloudIpamInternetRegistryAssociationApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class IpamInternetRegistryAssociation(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the internet registry association."""

    ipam_internet_registry_association_id: Optional[str] = Field(
        default=UNSET, alias="IpamInternetRegistryAssociationId"
    )
    """The ID of the internet registry association."""

    ipam_internet_registry_association_arn: Optional[str] = Field(
        default=UNSET, alias="IpamInternetRegistryAssociationArn"
    )
    """The Amazon Resource Name (ARN) of the internet registry association."""

    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """The ID of the associated IPAM."""

    ipam_region: Optional[str] = Field(default=UNSET, alias="IpamRegion")
    """The Amazon Web Services Region of the IPAM."""

    rir: Optional[RirIpamInternetRegistryAssociationOrStr] = Field(default=UNSET, alias="Rir")
    """The Regional Internet Registry. Possible values: ripe - RIPE NCC (Europe, the Middle East, and Central Asia).
    apnic - APNIC (Asia Pacific). arin - ARIN (North America). lacnic - LACNIC (Latin America and the Caribbean)."""

    organization_handle: Optional[str] = Field(default=UNSET, alias="OrganizationHandle")
    """The organization handle at the internet registry."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the internet registry association."""

    state: Optional[StateAmazonElasticComputeCloudIpamInternetRegistryAssociationApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the internet registry association. Valid values: pending-activation | pending-enable |
    create-in-progress | create-failed | enable-in-progress | enable-complete | enable-failed | delete-in-progress |
    delete-complete | delete-failed."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A message describing the current state of the internet registry association, including additional details such as
    the reason for a failure."""

    child_request_xml: Optional[str] = Field(default=UNSET, alias="ChildRequestXml")
    """The XML content for the child request to be submitted to the internet registry to complete the BPKI setup."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the internet registry association."""


class IpamInternetRegistryAssociationDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_internet_registry_association_id: NotRequired[str]
    ipam_internet_registry_association_arn: NotRequired[str]
    ipam_id: NotRequired[str]
    ipam_region: NotRequired[str]
    rir: NotRequired[RirIpamInternetRegistryAssociationOrStr]
    organization_handle: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudIpamInternetRegistryAssociationApiOrStr]
    state_message: NotRequired[str]
    child_request_xml: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
