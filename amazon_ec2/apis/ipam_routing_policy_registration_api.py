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
from ..models.action_batch_modify_ipam_routing_policy_registrations_request import (
    ActionBatchModifyIpamRoutingPolicyRegistrationsRequest,
    ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict,
)
from ..models.action_create_ipam_routing_policy_registration_request import (
    ActionCreateIpamRoutingPolicyRegistrationRequest,
    ActionCreateIpamRoutingPolicyRegistrationRequestDict,
)
from ..models.action_delete_ipam_routing_policy_registration_request import (
    ActionDeleteIpamRoutingPolicyRegistrationRequest,
    ActionDeleteIpamRoutingPolicyRegistrationRequestDict,
)
from ..models.action_get_ipam_routing_policy_registrations_request import (
    ActionGetIpamRoutingPolicyRegistrationsRequest,
    ActionGetIpamRoutingPolicyRegistrationsRequestDict,
)
from ..models.action_modify_ipam_routing_policy_registration_request import (
    ActionModifyIpamRoutingPolicyRegistrationRequest,
    ActionModifyIpamRoutingPolicyRegistrationRequestDict,
)
from ..server.server import Server


class IpamRoutingPolicyRegistrationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamRoutingPolicyRegistrationApiWithRawResponse(client, server, auth)

    def batch_modify_ipam_routing_policy_registrations(
        self,
        body: (
            ActionBatchModifyIpamRoutingPolicyRegistrationsRequest
            | ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies multiple routing policy registrations in a single operation. You can create, update, or delete Route
        Origin Authorizations (ROAs) in batch.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_modify_ipam_routing_policy_registrations(
                body, request_options=request_options
            ),
        )

    def create_ipam_routing_policy_registration(
        self,
        body: ActionCreateIpamRoutingPolicyRegistrationRequest | ActionCreateIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a routing policy registration and publishes Route Origin Authorizations (ROAs) to the RPKI for the
        specified CIDR prefix and ASNs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_ipam_routing_policy_registration(body, request_options=request_options)
        )

    def delete_ipam_routing_policy_registration(
        self,
        body: ActionDeleteIpamRoutingPolicyRegistrationRequest | ActionDeleteIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a routing policy registration for a specified CIDR prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_ipam_routing_policy_registration(body, request_options=request_options)
        )

    def get_ipam_routing_policy_registrations(
        self,
        body: ActionGetIpamRoutingPolicyRegistrationsRequest | ActionGetIpamRoutingPolicyRegistrationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves routing policy registrations for an IPAM internet registry association. Each registration
        represents a Route Origin Authorization (ROA) that has been created or is pending publication to the RPKI. We
        recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_ipam_routing_policy_registrations(body, request_options=request_options)
        )

    def modify_ipam_routing_policy_registration(
        self,
        body: ActionModifyIpamRoutingPolicyRegistrationRequest | ActionModifyIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing routing policy registration. You can update the authorized ASNs, maximum prefix length,
        and other properties of a Route Origin Authorization (ROA).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_ipam_routing_policy_registration(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> IpamRoutingPolicyRegistrationApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamRoutingPolicyRegistrationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamRoutingPolicyRegistrationApiWithRawResponse(client, server, auth)

    async def batch_modify_ipam_routing_policy_registrations(
        self,
        body: (
            ActionBatchModifyIpamRoutingPolicyRegistrationsRequest
            | ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies multiple routing policy registrations in a single operation. You can create, update, or delete Route
        Origin Authorizations (ROAs) in batch.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_modify_ipam_routing_policy_registrations(
                body, request_options=request_options
            ),
        )

    async def create_ipam_routing_policy_registration(
        self,
        body: ActionCreateIpamRoutingPolicyRegistrationRequest | ActionCreateIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a routing policy registration and publishes Route Origin Authorizations (ROAs) to the RPKI for the
        specified CIDR prefix and ASNs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_ipam_routing_policy_registration(body, request_options=request_options)
        )

    async def delete_ipam_routing_policy_registration(
        self,
        body: ActionDeleteIpamRoutingPolicyRegistrationRequest | ActionDeleteIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a routing policy registration for a specified CIDR prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ipam_routing_policy_registration(body, request_options=request_options)
        )

    async def get_ipam_routing_policy_registrations(
        self,
        body: ActionGetIpamRoutingPolicyRegistrationsRequest | ActionGetIpamRoutingPolicyRegistrationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves routing policy registrations for an IPAM internet registry association. Each registration
        represents a Route Origin Authorization (ROA) that has been created or is pending publication to the RPKI. We
        recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_ipam_routing_policy_registrations(body, request_options=request_options)
        )

    async def modify_ipam_routing_policy_registration(
        self,
        body: ActionModifyIpamRoutingPolicyRegistrationRequest | ActionModifyIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing routing policy registration. You can update the authorized ASNs, maximum prefix length,
        and other properties of a Route Origin Authorization (ROA).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_ipam_routing_policy_registration(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIpamRoutingPolicyRegistrationApiWithRawResponse:
        return self._with_raw_response


class IpamRoutingPolicyRegistrationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_modify_ipam_routing_policy_registrations(
        self,
        body: (
            ActionBatchModifyIpamRoutingPolicyRegistrationsRequest
            | ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies multiple routing policy registrations in a single operation. You can create, update, or delete Route
        Origin Authorizations (ROAs) in batch.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchModifyIpamRoutingPolicyRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionBatchModifyIpamRoutingPolicyRegistrationsRequest
                        | ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_ipam_routing_policy_registration(
        self,
        body: ActionCreateIpamRoutingPolicyRegistrationRequest | ActionCreateIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a routing policy registration and publishes Route Origin Authorizations (ROAs) to the RPKI for the
        specified CIDR prefix and ASNs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamRoutingPolicyRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamRoutingPolicyRegistrationRequest
                        | ActionCreateIpamRoutingPolicyRegistrationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_routing_policy_registration(
        self,
        body: ActionDeleteIpamRoutingPolicyRegistrationRequest | ActionDeleteIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a routing policy registration for a specified CIDR prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamRoutingPolicyRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamRoutingPolicyRegistrationRequest
                        | ActionDeleteIpamRoutingPolicyRegistrationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_ipam_routing_policy_registrations(
        self,
        body: ActionGetIpamRoutingPolicyRegistrationsRequest | ActionGetIpamRoutingPolicyRegistrationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves routing policy registrations for an IPAM internet registry association. Each registration
        represents a Route Origin Authorization (ROA) that has been created or is pending publication to the RPKI. We
        recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetIpamRoutingPolicyRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGetIpamRoutingPolicyRegistrationsRequest | ActionGetIpamRoutingPolicyRegistrationsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ipam_routing_policy_registration(
        self,
        body: ActionModifyIpamRoutingPolicyRegistrationRequest | ActionModifyIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an existing routing policy registration. You can update the authorized ASNs, maximum prefix length,
        and other properties of a Route Origin Authorization (ROA).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamRoutingPolicyRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyIpamRoutingPolicyRegistrationRequest
                        | ActionModifyIpamRoutingPolicyRegistrationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamRoutingPolicyRegistrationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def batch_modify_ipam_routing_policy_registrations(
        self,
        body: (
            ActionBatchModifyIpamRoutingPolicyRegistrationsRequest
            | ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies multiple routing policy registrations in a single operation. You can create, update, or delete Route
        Origin Authorizations (ROAs) in batch.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchModifyIpamRoutingPolicyRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionBatchModifyIpamRoutingPolicyRegistrationsRequest
                        | ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_ipam_routing_policy_registration(
        self,
        body: ActionCreateIpamRoutingPolicyRegistrationRequest | ActionCreateIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a routing policy registration and publishes Route Origin Authorizations (ROAs) to the RPKI for the
        specified CIDR prefix and ASNs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamRoutingPolicyRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamRoutingPolicyRegistrationRequest
                        | ActionCreateIpamRoutingPolicyRegistrationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_routing_policy_registration(
        self,
        body: ActionDeleteIpamRoutingPolicyRegistrationRequest | ActionDeleteIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a routing policy registration for a specified CIDR prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamRoutingPolicyRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamRoutingPolicyRegistrationRequest
                        | ActionDeleteIpamRoutingPolicyRegistrationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_ipam_routing_policy_registrations(
        self,
        body: ActionGetIpamRoutingPolicyRegistrationsRequest | ActionGetIpamRoutingPolicyRegistrationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves routing policy registrations for an IPAM internet registry association. Each registration
        represents a Route Origin Authorization (ROA) that has been created or is pending publication to the RPKI. We
        recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetIpamRoutingPolicyRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGetIpamRoutingPolicyRegistrationsRequest | ActionGetIpamRoutingPolicyRegistrationsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ipam_routing_policy_registration(
        self,
        body: ActionModifyIpamRoutingPolicyRegistrationRequest | ActionModifyIpamRoutingPolicyRegistrationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an existing routing policy registration. You can update the authorized ASNs, maximum prefix length,
        and other properties of a Route Origin Authorization (ROA).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamRoutingPolicyRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyIpamRoutingPolicyRegistrationRequest
                        | ActionModifyIpamRoutingPolicyRegistrationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
