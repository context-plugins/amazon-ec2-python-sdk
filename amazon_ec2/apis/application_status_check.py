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
from ..models.action_associate_application_status_check_request import (
    ActionAssociateApplicationStatusCheckRequest,
    ActionAssociateApplicationStatusCheckRequestDict,
)
from ..models.action_create_application_status_check_request import (
    ActionCreateApplicationStatusCheckRequest,
    ActionCreateApplicationStatusCheckRequestDict,
)
from ..models.action_delete_application_status_check_request import (
    ActionDeleteApplicationStatusCheckRequest,
    ActionDeleteApplicationStatusCheckRequestDict,
)
from ..models.action_describe_application_status_checks_request import (
    ActionDescribeApplicationStatusChecksRequest,
    ActionDescribeApplicationStatusChecksRequestDict,
)
from ..models.action_disassociate_application_status_check_request import (
    ActionDisassociateApplicationStatusCheckRequest,
    ActionDisassociateApplicationStatusCheckRequestDict,
)
from ..models.action_modify_application_status_check_request import (
    ActionModifyApplicationStatusCheckRequest,
    ActionModifyApplicationStatusCheckRequestDict,
)
from ..server.server import Server


class ApplicationStatusCheck:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationStatusCheckWithRawResponse(client, server, auth)

    def associate_application_status_check(
        self,
        body: ActionAssociateApplicationStatusCheckRequest | ActionAssociateApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an application status check with instances or tags. Once you create an association, health
        monitoring automatically begins for the specified instances or for instances that match the specified tags. The
        following rules apply: You must specify either TargetTagAssociations or InstanceIds, but not both. Specifying
        both results in an InvalidParameterCombination error. You must own the application status check. The check must
        already exist in your account. You must not leave tag keys blank. You can create a maximum of 50 tag
        associations for each application status check. You can use DisassociateApplicationStatusCheck to remove
        associations. You can associate tags so that the application status check automatically monitors all current and
        future instances that have the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_application_status_check(body, request_options=request_options))

    def create_application_status_check(
        self,
        body: ActionCreateApplicationStatusCheckRequest | ActionCreateApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an application status check for monitoring the health of applications running on your instances. You
        can configure the protocol, port, path, and thresholds for the health check. The following rules apply: You can
        create a maximum of 50 application status checks for each account. You must associate the check with instances
        or tags using AssociateApplicationStatusCheck before health checks start. You must set the Timeout value to less
        than the Interval value. You must start the Path with a forward slash (/). Default: /. You can specify
        Aggregation as included or excluded. If you do not specify a value, it defaults to included, which means the
        check contributes to the instance-level application status. You can use the following default values: Interval
        is 60 seconds, Timeout is 6 seconds, FailureThreshold is 2, SuccessThreshold is 2, StatusCodeMatcher is 200,
        InitializationGracePeriodSeconds is 300 seconds. You can tag the application status check during creation. For
        more information, see Tag your Amazon EC2 resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_application_status_check(body, request_options=request_options))

    def delete_application_status_check(
        self,
        body: ActionDeleteApplicationStatusCheckRequest | ActionDeleteApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an application status check. The following rules apply: Deleting a check automatically removes all of
        its associations. Use DescribeApplicationStatusChecks to view existing checks before deleting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_application_status_check(body, request_options=request_options))

    def describe_application_status_checks(
        self,
        body: ActionDescribeApplicationStatusChecksRequest | ActionDescribeApplicationStatusChecksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes application status checks, including configuration details such as protocol, port, path,
        thresholds, and associations. Results are paginated. Use the NextToken parameter to retrieve additional results.
        The following rules apply: If you do not specify any application status check IDs, all checks in your account
        are returned. Use DescribeApplicationStatus to see the actual health status of instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_application_status_checks(body, request_options=request_options))

    def disassociate_application_status_check(
        self,
        body: ActionDisassociateApplicationStatusCheckRequest | ActionDisassociateApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates an application status check from instances or tags. After disassociation, health monitoring
        stops for the affected instances. The following rules apply: You must specify either TargetTagAssociations or
        InstanceIds, but not both. Specifying both results in an InvalidParameterCombination error. The application
        status check must already exist and belong to your account. Tag keys must not be blank.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_application_status_check(body, request_options=request_options)
        )

    def modify_application_status_check(
        self,
        body: ActionModifyApplicationStatusCheckRequest | ActionModifyApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing application status check. You can update the protocol, port, path, thresholds, and other
        configuration settings. The following rules apply: The application status check must exist and belong to your
        account. Changes take effect on the next health check interval.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_application_status_check(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationStatusCheckWithRawResponse:
        return self._with_raw_response


class AsyncApplicationStatusCheck:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationStatusCheckWithRawResponse(client, server, auth)

    async def associate_application_status_check(
        self,
        body: ActionAssociateApplicationStatusCheckRequest | ActionAssociateApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an application status check with instances or tags. Once you create an association, health
        monitoring automatically begins for the specified instances or for instances that match the specified tags. The
        following rules apply: You must specify either TargetTagAssociations or InstanceIds, but not both. Specifying
        both results in an InvalidParameterCombination error. You must own the application status check. The check must
        already exist in your account. You must not leave tag keys blank. You can create a maximum of 50 tag
        associations for each application status check. You can use DisassociateApplicationStatusCheck to remove
        associations. You can associate tags so that the application status check automatically monitors all current and
        future instances that have the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_application_status_check(body, request_options=request_options)
        )

    async def create_application_status_check(
        self,
        body: ActionCreateApplicationStatusCheckRequest | ActionCreateApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an application status check for monitoring the health of applications running on your instances. You
        can configure the protocol, port, path, and thresholds for the health check. The following rules apply: You can
        create a maximum of 50 application status checks for each account. You must associate the check with instances
        or tags using AssociateApplicationStatusCheck before health checks start. You must set the Timeout value to less
        than the Interval value. You must start the Path with a forward slash (/). Default: /. You can specify
        Aggregation as included or excluded. If you do not specify a value, it defaults to included, which means the
        check contributes to the instance-level application status. You can use the following default values: Interval
        is 60 seconds, Timeout is 6 seconds, FailureThreshold is 2, SuccessThreshold is 2, StatusCodeMatcher is 200,
        InitializationGracePeriodSeconds is 300 seconds. You can tag the application status check during creation. For
        more information, see Tag your Amazon EC2 resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_application_status_check(body, request_options=request_options)
        )

    async def delete_application_status_check(
        self,
        body: ActionDeleteApplicationStatusCheckRequest | ActionDeleteApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an application status check. The following rules apply: Deleting a check automatically removes all of
        its associations. Use DescribeApplicationStatusChecks to view existing checks before deleting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_application_status_check(body, request_options=request_options)
        )

    async def describe_application_status_checks(
        self,
        body: ActionDescribeApplicationStatusChecksRequest | ActionDescribeApplicationStatusChecksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes application status checks, including configuration details such as protocol, port, path,
        thresholds, and associations. Results are paginated. Use the NextToken parameter to retrieve additional results.
        The following rules apply: If you do not specify any application status check IDs, all checks in your account
        are returned. Use DescribeApplicationStatus to see the actual health status of instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_application_status_checks(body, request_options=request_options)
        )

    async def disassociate_application_status_check(
        self,
        body: ActionDisassociateApplicationStatusCheckRequest | ActionDisassociateApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates an application status check from instances or tags. After disassociation, health monitoring
        stops for the affected instances. The following rules apply: You must specify either TargetTagAssociations or
        InstanceIds, but not both. Specifying both results in an InvalidParameterCombination error. The application
        status check must already exist and belong to your account. Tag keys must not be blank.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_application_status_check(body, request_options=request_options)
        )

    async def modify_application_status_check(
        self,
        body: ActionModifyApplicationStatusCheckRequest | ActionModifyApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing application status check. You can update the protocol, port, path, thresholds, and other
        configuration settings. The following rules apply: The application status check must exist and belong to your
        account. Changes take effect on the next health check interval.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_application_status_check(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApplicationStatusCheckWithRawResponse:
        return self._with_raw_response


class ApplicationStatusCheckWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_application_status_check(
        self,
        body: ActionAssociateApplicationStatusCheckRequest | ActionAssociateApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates an application status check with instances or tags. Once you create an association, health
        monitoring automatically begins for the specified instances or for instances that match the specified tags. The
        following rules apply: You must specify either TargetTagAssociations or InstanceIds, but not both. Specifying
        both results in an InvalidParameterCombination error. You must own the application status check. The check must
        already exist in your account. You must not leave tag keys blank. You can create a maximum of 50 tag
        associations for each application status check. You can use DisassociateApplicationStatusCheck to remove
        associations. You can associate tags so that the application status check automatically monitors all current and
        future instances that have the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateApplicationStatusCheckRequest | ActionAssociateApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_application_status_check(
        self,
        body: ActionCreateApplicationStatusCheckRequest | ActionCreateApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an application status check for monitoring the health of applications running on your instances. You
        can configure the protocol, port, path, and thresholds for the health check. The following rules apply: You can
        create a maximum of 50 application status checks for each account. You must associate the check with instances
        or tags using AssociateApplicationStatusCheck before health checks start. You must set the Timeout value to less
        than the Interval value. You must start the Path with a forward slash (/). Default: /. You can specify
        Aggregation as included or excluded. If you do not specify a value, it defaults to included, which means the
        check contributes to the instance-level application status. You can use the following default values: Interval
        is 60 seconds, Timeout is 6 seconds, FailureThreshold is 2, SuccessThreshold is 2, StatusCodeMatcher is 200,
        InitializationGracePeriodSeconds is 300 seconds. You can tag the application status check during creation. For
        more information, see Tag your Amazon EC2 resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateApplicationStatusCheckRequest | ActionCreateApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_application_status_check(
        self,
        body: ActionDeleteApplicationStatusCheckRequest | ActionDeleteApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an application status check. The following rules apply: Deleting a check automatically removes all of
        its associations. Use DescribeApplicationStatusChecks to view existing checks before deleting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteApplicationStatusCheckRequest | ActionDeleteApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_application_status_checks(
        self,
        body: ActionDescribeApplicationStatusChecksRequest | ActionDescribeApplicationStatusChecksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes application status checks, including configuration details such as protocol, port, path,
        thresholds, and associations. Results are paginated. Use the NextToken parameter to retrieve additional results.
        The following rules apply: If you do not specify any application status check IDs, all checks in your account
        are returned. Use DescribeApplicationStatus to see the actual health status of instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeApplicationStatusChecks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeApplicationStatusChecksRequest | ActionDescribeApplicationStatusChecksRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_application_status_check(
        self,
        body: ActionDisassociateApplicationStatusCheckRequest | ActionDisassociateApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates an application status check from instances or tags. After disassociation, health monitoring
        stops for the affected instances. The following rules apply: You must specify either TargetTagAssociations or
        InstanceIds, but not both. Specifying both results in an InvalidParameterCombination error. The application
        status check must already exist and belong to your account. Tag keys must not be blank.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateApplicationStatusCheckRequest
                        | ActionDisassociateApplicationStatusCheckRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_application_status_check(
        self,
        body: ActionModifyApplicationStatusCheckRequest | ActionModifyApplicationStatusCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an existing application status check. You can update the protocol, port, path, thresholds, and other
        configuration settings. The following rules apply: The application status check must exist and belong to your
        account. Changes take effect on the next health check interval.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyApplicationStatusCheckRequest | ActionModifyApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncApplicationStatusCheckWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_application_status_check(
        self,
        body: ActionAssociateApplicationStatusCheckRequest | ActionAssociateApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates an application status check with instances or tags. Once you create an association, health
        monitoring automatically begins for the specified instances or for instances that match the specified tags. The
        following rules apply: You must specify either TargetTagAssociations or InstanceIds, but not both. Specifying
        both results in an InvalidParameterCombination error. You must own the application status check. The check must
        already exist in your account. You must not leave tag keys blank. You can create a maximum of 50 tag
        associations for each application status check. You can use DisassociateApplicationStatusCheck to remove
        associations. You can associate tags so that the application status check automatically monitors all current and
        future instances that have the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateApplicationStatusCheckRequest | ActionAssociateApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_application_status_check(
        self,
        body: ActionCreateApplicationStatusCheckRequest | ActionCreateApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an application status check for monitoring the health of applications running on your instances. You
        can configure the protocol, port, path, and thresholds for the health check. The following rules apply: You can
        create a maximum of 50 application status checks for each account. You must associate the check with instances
        or tags using AssociateApplicationStatusCheck before health checks start. You must set the Timeout value to less
        than the Interval value. You must start the Path with a forward slash (/). Default: /. You can specify
        Aggregation as included or excluded. If you do not specify a value, it defaults to included, which means the
        check contributes to the instance-level application status. You can use the following default values: Interval
        is 60 seconds, Timeout is 6 seconds, FailureThreshold is 2, SuccessThreshold is 2, StatusCodeMatcher is 200,
        InitializationGracePeriodSeconds is 300 seconds. You can tag the application status check during creation. For
        more information, see Tag your Amazon EC2 resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateApplicationStatusCheckRequest | ActionCreateApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_application_status_check(
        self,
        body: ActionDeleteApplicationStatusCheckRequest | ActionDeleteApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an application status check. The following rules apply: Deleting a check automatically removes all of
        its associations. Use DescribeApplicationStatusChecks to view existing checks before deleting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteApplicationStatusCheckRequest | ActionDeleteApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_application_status_checks(
        self,
        body: ActionDescribeApplicationStatusChecksRequest | ActionDescribeApplicationStatusChecksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes application status checks, including configuration details such as protocol, port, path,
        thresholds, and associations. Results are paginated. Use the NextToken parameter to retrieve additional results.
        The following rules apply: If you do not specify any application status check IDs, all checks in your account
        are returned. Use DescribeApplicationStatus to see the actual health status of instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeApplicationStatusChecks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeApplicationStatusChecksRequest | ActionDescribeApplicationStatusChecksRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_application_status_check(
        self,
        body: ActionDisassociateApplicationStatusCheckRequest | ActionDisassociateApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates an application status check from instances or tags. After disassociation, health monitoring
        stops for the affected instances. The following rules apply: You must specify either TargetTagAssociations or
        InstanceIds, but not both. Specifying both results in an InvalidParameterCombination error. The application
        status check must already exist and belong to your account. Tag keys must not be blank.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateApplicationStatusCheckRequest
                        | ActionDisassociateApplicationStatusCheckRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_application_status_check(
        self,
        body: ActionModifyApplicationStatusCheckRequest | ActionModifyApplicationStatusCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an existing application status check. You can update the protocol, port, path, thresholds, and other
        configuration settings. The following rules apply: The application status check must exist and belong to your
        account. Changes take effect on the next health check interval.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyApplicationStatusCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyApplicationStatusCheckRequest | ActionModifyApplicationStatusCheckRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
