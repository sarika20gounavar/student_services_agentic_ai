from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Student Services")


@mcp.tool()
def get_courses() -> list[str]:
    """Get available college courses."""
    return ["MCA", "BCA", "BSc Computer Science", "MBA"]


@mcp.tool()
def check_fees(course: str) -> int | str:
    """Check sample annual course fees (in INR)."""
    fees = {
        "MCA": 80000,
        "BCA": 45000,
        "BSC COMPUTER SCIENCE": 50000,
        "MBA": 100000,
    }
    return fees.get(course.strip().upper(), "Course not found")


@mcp.tool()
def book_counselling(student_name: str, date: str) -> dict:
    """Create a simulated counselling booking."""
    return {
        "status": "Booking request received",
        "student_name": student_name,
        "date": date,
        "message": f"Counselling slot simulated for {student_name} on {date}.",
    }


if __name__ == "__main__":
    mcp.run()