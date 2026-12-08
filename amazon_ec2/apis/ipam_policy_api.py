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
from ..models.action_create_ipam_policy_request import ActionCreateIpamPolicyRequest, ActionCreateIpamPolicyRequestDict
from ..models.action_delete_ipam_policy_request import ActionDeleteIpamPolicyRequest, ActionDeleteIpamPolicyRequestDict
from ..models.action_describe_ipam_policies_request import (
    ActionDescribeIpamPoliciesRequest,
    ActionDescribeIpamPoliciesRequestDict,
)
from ..models.action_disable_ipam_policy_request import (
    ActionDisableIpamPolicyRequest,
    ActionDisableIpamPolicyRequestDict,
)
from ..models.action_enable_ipam_policy_request import ActionEnableIpamPolicyRequest, ActionEnableIpamPolicyRequestDict
from ..server.server import Server


class IpamPolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamPolicyApiWithRawResponse(client, server, auth)

    def create_ipam_policy(
        self,
        body: ActionCreateIpamPolicyRequest | ActionCreateIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ipam_policy(body, request_options=request_options))

    def delete_ipam_policy(
        self,
        body: ActionDeleteIpamPolicyRequest | ActionDeleteIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ipam_policy(body, request_options=request_options))

    def describe_ipam_policies(
        self,
        body: ActionDescribeIpamPoliciesRequest | ActionDescribeIpamPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM policies. An IPAM policy is a set of rules that define how public IPv4 addresses
        from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to
        IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied
        to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ipam_policies(body, request_options=request_options))

    def disable_ipam_policy(
        self,
        body: ActionDisableIpamPolicyRequest | ActionDisableIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_ipam_policy(body, request_options=request_options))

    def enable_ipam_policy(
        self,
        body: ActionEnableIpamPolicyRequest | ActionEnableIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_ipam_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IpamPolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamPolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamPolicyApiWithRawResponse(client, server, auth)

    async def create_ipam_policy(
        self,
        body: ActionCreateIpamPolicyRequest | ActionCreateIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_ipam_policy(body, request_options=request_options))

    async def delete_ipam_policy(
        self,
        body: ActionDeleteIpamPolicyRequest | ActionDeleteIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_ipam_policy(body, request_options=request_options))

    async def describe_ipam_policies(
        self,
        body: ActionDescribeIpamPoliciesRequest | ActionDescribeIpamPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM policies. An IPAM policy is a set of rules that define how public IPv4 addresses
        from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to
        IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied
        to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_ipam_policies(body, request_options=request_options))

    async def disable_ipam_policy(
        self,
        body: ActionDisableIpamPolicyRequest | ActionDisableIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_ipam_policy(body, request_options=request_options))

    async def enable_ipam_policy(
        self,
        body: ActionEnableIpamPolicyRequest | ActionEnableIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_ipam_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIpamPolicyApiWithRawResponse:
        return self._with_raw_response


class IpamPolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ipam_policy(
        self,
        body: ActionCreateIpamPolicyRequest | ActionCreateIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateIpamPolicyRequest | ActionCreateIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_policy(
        self,
        body: ActionDeleteIpamPolicyRequest | ActionDeleteIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIpamPolicyRequest | ActionDeleteIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_policies(
        self,
        body: ActionDescribeIpamPoliciesRequest | ActionDescribeIpamPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM policies. An IPAM policy is a set of rules that define how public IPv4 addresses
        from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to
        IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied
        to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamPoliciesRequest | ActionDescribeIpamPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_ipam_policy(
        self,
        body: ActionDisableIpamPolicyRequest | ActionDisableIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDisableIpamPolicyRequest | ActionDisableIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_ipam_policy(
        self,
        body: ActionEnableIpamPolicyRequest | ActionEnableIpamPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnableIpamPolicyRequest | ActionEnableIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamPolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ipam_policy(
        self,
        body: ActionCreateIpamPolicyRequest | ActionCreateIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateIpamPolicyRequest | ActionCreateIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_policy(
        self,
        body: ActionDeleteIpamPolicyRequest | ActionDeleteIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIpamPolicyRequest | ActionDeleteIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_policies(
        self,
        body: ActionDescribeIpamPoliciesRequest | ActionDescribeIpamPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM policies. An IPAM policy is a set of rules that define how public IPv4 addresses
        from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to
        IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied
        to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamPoliciesRequest | ActionDescribeIpamPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_ipam_policy(
        self,
        body: ActionDisableIpamPolicyRequest | ActionDisableIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDisableIpamPolicyRequest | ActionDisableIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_ipam_policy(
        self,
        body: ActionEnableIpamPolicyRequest | ActionEnableIpamPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables an IPAM policy. An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM
        pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
        pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
        multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
        Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
        within Amazon Web Services Organizations. For more information, see Define public IPv4 allocation strategy with
        IPAM policies in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableIpamPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnableIpamPolicyRequest | ActionEnableIpamPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
