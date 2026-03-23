"""
Validators for NGSI-v2 entity attributes
"""
import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_color(color):
    """Validate hex color format (#RRGGBB)"""
    pattern = r'^#[0-9A-Fa-f]{6}$'
    return re.match(pattern, color) is not None

def validate_country_code(code):
    """Validate ISO 3166-1 alpha-2 country code"""
    pattern = r'^[A-Z]{2}$'
    return re.match(pattern, code) is not None

def validate_coordinates(latitude, longitude):
    """Validate WGS84 coordinates"""
    try:
        lat = float(latitude)
        lon = float(longitude)
        return -90 <= lat <= 90 and -180 <= lon <= 180
    except (ValueError, TypeError):
        return False

def validate_skills(skills):
    """Validate employee skills (enum check)"""
    allowed_skills = ['MachineryDriving', 'WritingReports', 'CustomerRelationships']
    if not isinstance(skills, list):
        return False
    if len(skills) > 3:
        return False
    return all(skill in allowed_skills for skill in skills)

def validate_positive_number(value):
    """Validate positive number"""
    try:
        num = float(value)
        return num > 0
    except (ValueError, TypeError):
        return False

def validate_percentage(value):
    """Validate percentage (0-100)"""
    try:
        num = float(value)
        return 0 <= num <= 100
    except (ValueError, TypeError):
        return False

def validate_date(date_str):
    """Validate ISO 8601 datetime"""
    try:
        datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        return True
    except (ValueError, AttributeError):
        return False
