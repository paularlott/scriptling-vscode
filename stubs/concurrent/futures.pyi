"""
Scriptling concurrent.futures Library - Type stubs for IntelliSense support.

Python-compatible thread pools: ThreadPoolExecutor runs calls on worker
threads and returns Futures. Workers are runtime background tasks: they count
against the background task and memory limits and stop with the host's
cancellation and timeout. Script code runs under the interpreter lock, so
calls that block (sleep, HTTP, subprocess, database) run concurrently.

Requires host registration (runtime.RegisterFutures); the CLI registers it
(disable with --disable-lib concurrent.futures). ProcessPoolExecutor is not
supported.
"""

from typing import Any, Callable, Generic, Iterable, Iterator, NamedTuple, Optional, Set, Tuple, TypeVar

_T = TypeVar("_T")

FIRST_COMPLETED: str
"""wait() returns when any future finishes or is cancelled."""
FIRST_EXCEPTION: str
"""wait() returns when any future raises, or when all complete."""
ALL_COMPLETED: str
"""wait() returns when every future is done (the default)."""


class CancelledError(Exception):
    """Raised by result() and exception() of a cancelled future."""
    ...


TimeoutError = TimeoutError
"""The built-in TimeoutError (as in Python 3.11+), raised when a wait times out."""


class BrokenExecutor(RuntimeError):
    """Raised when an executor's initializer failed; the executor is unusable."""
    ...


class InvalidStateError(Exception):
    """Raised by set_result()/set_exception() on a future that is already done."""
    ...


class Future(Generic[_T]):
    """The pending result of one call."""

    def result(self, timeout: Optional[float] = None) -> _T:
        """
        Wait for the call and return its value.

        If the call raised, the same exception is raised here with its
        original type. Waiting releases the interpreter lock.

        Raises:
            TimeoutError: The call did not finish within timeout seconds.
            CancelledError: The future was cancelled.
        """
        ...

    def exception(self, timeout: Optional[float] = None) -> Optional[BaseException]:
        """
        Wait for the call and return the exception it raised, or None.

        Raises:
            TimeoutError: The call did not finish within timeout seconds.
            CancelledError: The future was cancelled.
        """
        ...

    def done(self) -> bool:
        """True once the call finished or the future was cancelled."""
        ...

    def running(self) -> bool:
        """True while the call is executing."""
        ...

    def cancelled(self) -> bool:
        """True if the future was cancelled."""
        ...

    def cancel(self) -> bool:
        """
        Cancel a call that has not started.

        Returns True if the future is (now) cancelled, False if the call is
        running or has finished.
        """
        ...

    def add_done_callback(self, fn: Callable[["Future[_T]"], Any]) -> None:
        """
        Call fn(future) when the future is done, or immediately if it is.
        An exception raised by fn is reported on stderr and ignored.
        """
        ...

    def set_result(self, result: _T) -> None:
        """Complete a future created with Future() (tests, custom executors)."""
        ...

    def set_exception(self, exception: BaseException) -> None:
        """Complete a future created with Future() with an exception."""
        ...


class ThreadPoolExecutor:
    """
    An executor running calls on a pool of worker threads.

    Use as a context manager: leaving the with block calls
    shutdown(wait=True).

    Example:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=4) as ex:
            results = list(ex.map(fetch, urls))
    """

    def __init__(
        self,
        max_workers: Optional[int] = None,
        thread_name_prefix: str = "",
        initializer: Optional[Callable[..., Any]] = None,
        initargs: Tuple[Any, ...] = (),
    ) -> None:
        """
        Parameters:
            max_workers         Most calls running at once (default min(32, CPUs + 4)).
                                The background task limit can lower it further.
            thread_name_prefix  Accepted for compatibility, ignored.
            initializer         Called as initializer(*initargs) as each worker starts.
            initargs            Arguments for initializer.

        Raises:
            ValueError: max_workers is not greater than 0.
        """
        ...

    def submit(self, fn: Callable[..., _T], /, *args: Any, **kwargs: Any) -> Future[_T]:
        """
        Schedule fn(*args, **kwargs) and return a Future.

        The call runs in this script's environment (it sees its globals);
        arguments are passed as they are, not copied.

        Raises:
            RuntimeError: After shutdown(), or when no worker can start because
                the background task limit is used up.
            BrokenExecutor: An initializer failed.
        """
        ...

    def map(
        self,
        fn: Callable[..., _T],
        *iterables: Iterable[Any],
        timeout: Optional[float] = None,
        chunksize: int = 1,
    ) -> Iterator[_T]:
        """
        Run fn over the iterables concurrently; results come in input order.

        All calls are submitted at once. A call that raised re-raises when its
        result is reached; timeout (seconds from the map() call) raises
        TimeoutError. chunksize is accepted and ignored.
        """
        ...

    def shutdown(self, wait: bool = True, *, cancel_futures: bool = False) -> None:
        """
        Stop accepting work. With wait=True, block until every submitted call
        has finished; with cancel_futures=True, cancel calls not yet started.
        """
        ...

    def __enter__(self) -> "ThreadPoolExecutor": ...

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> bool: ...


class ProcessPoolExecutor:
    """Not supported in Scriptling: constructing one raises NotImplementedError."""

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...


class DoneAndNotDoneFutures(NamedTuple):
    """The result of wait()."""

    done: Set[Future[Any]]
    not_done: Set[Future[Any]]


def wait(
    fs: Iterable[Future[Any]],
    timeout: Optional[float] = None,
    return_when: str = ALL_COMPLETED,
) -> DoneAndNotDoneFutures:
    """
    Wait for futures and return (done, not_done) sets.

    Returns when return_when (FIRST_COMPLETED, FIRST_EXCEPTION or
    ALL_COMPLETED) is met or the timeout passes; a timeout does not raise.
    """
    ...


def as_completed(fs: Iterable[Future[_T]], timeout: Optional[float] = None) -> Iterator[Future[_T]]:
    """
    Iterate futures as they finish (or are cancelled); finished ones first.

    Raises:
        TimeoutError: From the iterator, when futures are still unfinished
            timeout seconds after the call.
    """
    ...
