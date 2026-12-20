from .base import CourseProvider

class MockProvider(CourseProvider):
    """Development-only fixture. These are examples, not real Next Toppers records."""
    async def list_courses(self):
        return [{"id": "demo-course", "name": "Demo course", "source": "demo", "is_demo": True}]

    async def get_course(self, course_id: str):
        if course_id == "demo-course":
            return {"id": "demo-course", "name": "Demo course", "source": "demo", "is_demo": True}
        return None

    async def list_subjects(self, course_id: str):
        if course_id != "demo-course":
            return []
        return [{"id": "demo-subject", "name": "Sample subject", "course_id": course_id, "is_demo": True}]
