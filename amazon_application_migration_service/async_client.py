from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.applications import AsyncApplications
from .apis.exports import AsyncExports
from .apis.jobs import AsyncJobs
from .apis.launch import AsyncLaunch
from .apis.lifecycle_hooks import AsyncLifecycleHooks
from .apis.network_migration import AsyncNetworkMigration
from .apis.operations import AsyncOperations
from .apis.replication import AsyncReplication
from .apis.source_servers import AsyncSourceServers
from .apis.tags import AsyncTags
from .apis.vcenter_clients import AsyncVcenterClients
from .apis.waves import AsyncWaves
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonApplicationMigrationServiceClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonApplicationMigrationServiceClient(BaseAmazonApplicationMigrationServiceClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonApplicationMigrationServiceClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_APPLICATION_MIGRATION_SERVICE_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def applications(self) -> AsyncApplications:
        return AsyncApplications(self._raw_client, self._server, self._auth)

    @cached_property
    def exports(self) -> AsyncExports:
        return AsyncExports(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> AsyncJobs:
        return AsyncJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def launch(self) -> AsyncLaunch:
        return AsyncLaunch(self._raw_client, self._server, self._auth)

    @cached_property
    def lifecycle_hooks(self) -> AsyncLifecycleHooks:
        return AsyncLifecycleHooks(self._raw_client, self._server, self._auth)

    @cached_property
    def network_migration(self) -> AsyncNetworkMigration:
        return AsyncNetworkMigration(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def replication(self) -> AsyncReplication:
        return AsyncReplication(self._raw_client, self._server, self._auth)

    @cached_property
    def source_servers(self) -> AsyncSourceServers:
        return AsyncSourceServers(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def vcenter_clients(self) -> AsyncVcenterClients:
        return AsyncVcenterClients(self._raw_client, self._server, self._auth)

    @cached_property
    def waves(self) -> AsyncWaves:
        return AsyncWaves(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonApplicationMigrationServiceClient
