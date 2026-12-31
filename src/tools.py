from pathlib import Path


LEAVE_POLICY_PATH = Path(__file__).resolve().parents[1] / "docs" / "leave_policy.txt"

Name_info = "Jiya is a 9 year old girl and is annoying"


def lookup_policy(question: str) -> str:
    """Look up a company policy passage for an employee question."""
    if "leave" in question.lower():
        return LEAVE_POLICY_PATH.read_text(encoding="utf-8").strip()
    return "No matching policy found."


def lookup_name_info(name: str) -> str:
    """Look up information about a specific employee."""
    if name.lower() == "jiya":
        return Name_info
    return "No matching employee found."
