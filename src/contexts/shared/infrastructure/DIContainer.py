from typing import Any, Callable, Dict, Tuple, Type, TypeVar, Union

T = TypeVar('T')

class DIContainer:
    def __init__(self) -> None:
        self._use_cases: Dict[Type, Tuple[Callable, bool]] = {}
        self._singletons: Dict[Type, Any] = {}

    def register(self, port: Type[T], adapter: Callable[[], T], singleton: bool = False):
        self._use_cases[port] = (adapter, singleton)
        return self

    def get(self, port: Type[T]) -> T:
        if port not in self._use_cases:
            raise ValueError(f"Use case {port} not found")

        adapter, is_singleton = self._use_cases[port]

        if is_singleton:
            if port not in self._singletons:
                self._singletons[port] = self._create_instance(adapter)

            return self._singletons[port]

        return self._create_instance(adapter)

    def _create_instance(self, adapter: Callable[[], T]):
        if callable(adapter):
            return adapter()
