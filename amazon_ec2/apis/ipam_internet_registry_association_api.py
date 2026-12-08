from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_create_ipam_internet_registry_association_request import (
    ActionCreateIpamInternetRegistryAssociationRequest,
    ActionCreateIpamInternetRegistryAssociationRequestDict,
)
from ..models.action_delete_ipam_internet_registry_association_request import (
    ActionDeleteIpamInternetRegistryAssociationRequest,
    ActionDeleteIpamInternetRegistryAssociationRequestDict,
)
from ..models.action_describe_ipam_internet_registry_associations_request import (
    ActionDescribeIpamInternetRegistryAssociationsRequest,
    ActionDescribeIpamInternetRegistryAssociationsRequestDict,
)
from ..models.action_enable_ipam_internet_registry_association_request import (
    ActionEnableIpamInternetRegistryAssociationRequest,
    ActionEnableIpamInternetRegistryAssociationRequestDict,
)
from ..server.server import Server


class IpamInternetRegistryAssociationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamInternetRegistryAssociationApiWithRawResponse(client, server, auth)

    def create_ipam_internet_registry_association(
        self,
        body: (
            ActionCreateIpamInternetRegistryAssociationRequest | ActionCreateIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an association between an IPAM and a Regional Internet Registry (RIR) for Resource Public Key
        Infrastructure (RPKI) management. You can use this association to create Route Origin Authorizations (ROAs) for
        IP address prefixes registered with the internet registry. Your IPAM must be in the Advanced tier to use this
        feature.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_ipam_internet_registry_association(body, request_options=request_options)
        )

    def delete_ipam_internet_registry_association(
        self,
        body: (
            ActionDeleteIpamInternetRegistryAssociationRequest | ActionDeleteIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM internet registry association. Before deleting, you must remove all routing policy
        registrations associated with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_ipam_internet_registry_association(body, request_options=request_options)
        )

    def describe_ipam_internet_registry_associations(
        self,
        body: (
            ActionDescribeIpamInternetRegistryAssociationsRequest
            | ActionDescribeIpamInternetRegistryAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM internet registry associations. We recommend using pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_ipam_internet_registry_associations(body, request_options=request_options)
        )

    def enable_ipam_internet_registry_association(
        self,
        body: (
            ActionEnableIpamInternetRegistryAssociationRequest | ActionEnableIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Resource Public Key Infrastructure (RPKI) on an existing IPAM internet registry association by
        providing BGP Public Key Infrastructure (BPKI) certificate details. After enabling, you can create Route Origin
        Authorizations (ROAs) for prefixes registered with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_ipam_internet_registry_association(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> IpamInternetRegistryAssociationApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamInternetRegistryAssociationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamInternetRegistryAssociationApiWithRawResponse(client, server, auth)

    async def create_ipam_internet_registry_association(
        self,
        body: (
            ActionCreateIpamInternetRegistryAssociationRequest | ActionCreateIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an association between an IPAM and a Regional Internet Registry (RIR) for Resource Public Key
        Infrastructure (RPKI) management. You can use this association to create Route Origin Authorizations (ROAs) for
        IP address prefixes registered with the internet registry. Your IPAM must be in the Advanced tier to use this
        feature.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_ipam_internet_registry_association(
                body, request_options=request_options
            ),
        )

    async def delete_ipam_internet_registry_association(
        self,
        body: (
            ActionDeleteIpamInternetRegistryAssociationRequest | ActionDeleteIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM internet registry association. Before deleting, you must remove all routing policy
        registrations associated with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ipam_internet_registry_association(
                body, request_options=request_options
            ),
        )

    async def describe_ipam_internet_registry_associations(
        self,
        body: (
            ActionDescribeIpamInternetRegistryAssociationsRequest
            | ActionDescribeIpamInternetRegistryAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM internet registry associations. We recommend using pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ipam_internet_registry_associations(
                body, request_options=request_options
            ),
        )

    async def enable_ipam_internet_registry_association(
        self,
        body: (
            ActionEnableIpamInternetRegistryAssociationRequest | ActionEnableIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Resource Public Key Infrastructure (RPKI) on an existing IPAM internet registry association by
        providing BGP Public Key Infrastructure (BPKI) certificate details. After enabling, you can create Route Origin
        Authorizations (ROAs) for prefixes registered with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_ipam_internet_registry_association(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIpamInternetRegistryAssociationApiWithRawResponse:
        return self._with_raw_response


class IpamInternetRegistryAssociationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ipam_internet_registry_association(
        self,
        body: (
            ActionCreateIpamInternetRegistryAssociationRequest | ActionCreateIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an association between an IPAM and a Regional Internet Registry (RIR) for Resource Public Key
        Infrastructure (RPKI) management. You can use this association to create Route Origin Authorizations (ROAs) for
        IP address prefixes registered with the internet registry. Your IPAM must be in the Advanced tier to use this
        feature.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamInternetRegistryAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamInternetRegistryAssociationRequest
                        | ActionCreateIpamInternetRegistryAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_internet_registry_association(
        self,
        body: (
            ActionDeleteIpamInternetRegistryAssociationRequest | ActionDeleteIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM internet registry association. Before deleting, you must remove all routing policy
        registrations associated with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamInternetRegistryAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamInternetRegistryAssociationRequest
                        | ActionDeleteIpamInternetRegistryAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_internet_registry_associations(
        self,
        body: (
            ActionDescribeIpamInternetRegistryAssociationsRequest
            | ActionDescribeIpamInternetRegistryAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM internet registry associations. We recommend using pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamInternetRegistryAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeIpamInternetRegistryAssociationsRequest
                        | ActionDescribeIpamInternetRegistryAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_ipam_internet_registry_association(
        self,
        body: (
            ActionEnableIpamInternetRegistryAssociationRequest | ActionEnableIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Resource Public Key Infrastructure (RPKI) on an existing IPAM internet registry association by
        providing BGP Public Key Infrastructure (BPKI) certificate details. After enabling, you can create Route Origin
        Authorizations (ROAs) for prefixes registered with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableIpamInternetRegistryAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableIpamInternetRegistryAssociationRequest
                        | ActionEnableIpamInternetRegistryAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamInternetRegistryAssociationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_ipam_internet_registry_association(
        self,
        body: (
            ActionCreateIpamInternetRegistryAssociationRequest | ActionCreateIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an association between an IPAM and a Regional Internet Registry (RIR) for Resource Public Key
        Infrastructure (RPKI) management. You can use this association to create Route Origin Authorizations (ROAs) for
        IP address prefixes registered with the internet registry. Your IPAM must be in the Advanced tier to use this
        feature.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamInternetRegistryAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamInternetRegistryAssociationRequest
                        | ActionCreateIpamInternetRegistryAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_internet_registry_association(
        self,
        body: (
            ActionDeleteIpamInternetRegistryAssociationRequest | ActionDeleteIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM internet registry association. Before deleting, you must remove all routing policy
        registrations associated with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamInternetRegistryAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamInternetRegistryAssociationRequest
                        | ActionDeleteIpamInternetRegistryAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_internet_registry_associations(
        self,
        body: (
            ActionDescribeIpamInternetRegistryAssociationsRequest
            | ActionDescribeIpamInternetRegistryAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM internet registry associations. We recommend using pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamInternetRegistryAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeIpamInternetRegistryAssociationsRequest
                        | ActionDescribeIpamInternetRegistryAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_ipam_internet_registry_association(
        self,
        body: (
            ActionEnableIpamInternetRegistryAssociationRequest | ActionEnableIpamInternetRegistryAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Resource Public Key Infrastructure (RPKI) on an existing IPAM internet registry association by
        providing BGP Public Key Infrastructure (BPKI) certificate details. After enabling, you can create Route Origin
        Authorizations (ROAs) for prefixes registered with the internet registry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableIpamInternetRegistryAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableIpamInternetRegistryAssociationRequest
                        | ActionEnableIpamInternetRegistryAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
