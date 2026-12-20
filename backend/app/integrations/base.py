from abc import ABC, abstractmethod
from typing import Any

class CourseProvider(ABC):
    @abstractmethod
    async def list_courses(self) -> list[dict[str, Any]]: ...

    @abstractmethod
    async def get_course(self, course_id: str) -> dict[str, Any] | None: ...

    @abstractmethod
    async def list_subjects(self, course_id: str) -> list[dict[str, Any]]: ...
