from abc import ABC, abstractmethod


class MockFactory[T](ABC):
    @abstractmethod
    def build_one(self) -> T: ...

    def build_many(self, count: int) -> list[T]:
        return [self.build_one() for _ in range(count)]
