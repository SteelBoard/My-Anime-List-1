import enum


class Bookmarks(enum.Enum):
    WATCHING = "watching"
    COMPLETED = "completed"
    ON_HOLD = "on hold"
    DROPPED = "dropped"
    PLAN_TO_WATCH = "plan to watch"
