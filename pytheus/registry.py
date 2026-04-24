from logging import getLogger
from threading import Lock
from typing import Dict, Iterable, Optional, Protocol

from pytheus.utils import MetricType

logger = getLogger(__name__)


class Collector(Protocol):
    name: str
    description: str
    type_: MetricType

    def collect(self) -> Iterable:
        ...


class Registry(Protocol):
    prefix: Optional[str]

    def register(self, collector: Collector) -> None:
        ...

    def unregister(self, collector: Collector) -> None:
        ...

    def collect(self) -> Iterable:
        ...


class CollectorRegistry:
    def __init__(self, prefix: Optional[str] = None) -> None:
        self._lock = Lock()
        self.prefix = prefix
        self._collectors: Dict[str, Collector] = {}

    def register(self, collector: Collector) -> None:
        pass

    def unregister(self, collector: Collector) -> None:
        pass

    def collect(self) -> Iterable[Collector]:
        yield from self._collectors.values()


class CollectorRegistryProxy:
    def __init__(self, registry: Optional[Registry] = None) -> None:
        self._registry = registry or CollectorRegistry()
        self.prefix = self._registry.prefix

    def set_registry(self, registry: Registry) -> None:
        pass

    def register(self, collector: Collector) -> None:
        pass

    def unregister(self, collector: Collector) -> None:
        pass

    def collect(self) -> Iterable:
        return self._registry.collect()


REGISTRY = CollectorRegistryProxy()
