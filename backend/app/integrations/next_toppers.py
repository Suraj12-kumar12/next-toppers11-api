from .base import CourseProvider

class NextToppersProvider(CourseProvider):
    """Adapter placeholder. Implement only against official docs and authorized credentials."""
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip("/")
        self.token = token

    async def list_courses(self):
        raise NotImplementedError("Official endpoint mapping requires authorized Next Toppers API documentation.")

    async def get_course(self, course_id: str):
        raise NotImplementedError("Official endpoint mapping requires authorized Next Toppers API documentation.")

    async def list_subjects(self, course_id: str):
        raise NotImplementedError("Official endpoint mapping requires authorized Next Toppers API documentation.")
