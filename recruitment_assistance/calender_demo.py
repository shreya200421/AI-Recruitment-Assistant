from mcp_servers.calendar_mcp import (
    schedule_interview,
    get_interviews
)

schedule_interview(
    "Shreya Singh",
    "2026-06-08",
    "10:00 AM"
)

print(
    get_interviews()
)	
