"""
Mock Data for Python Practice Exercises
Each section contains realistic test data for the corresponding exercise
"""

# ============================================================================
# STRING PROCESSING
# ============================================================================

# Exercise 1: Email Validator
emails_to_validate = [
    "john.doe@example.com",           # Valid
    "user@domain.co.uk",              # Valid
    "invalid.email@",                 # Invalid - no domain
    "no-at-sign.com",                 # Invalid - no @
    "double..dot@example.com",        # Invalid - consecutive dots
    "user@domain",                    # Invalid - no extension
    "user name@example.com",          # Invalid - space
    "valid+tag@company.org",          # Valid - with +
    "@example.com",                   # Invalid - no local part
    "test@sub.domain.com",            # Valid - subdomain
]

ALLOWED_TLDS = {"com", "net", "org", "info", "biz", "edu", "gov", "br", "us", "uk", "jp", "de", "com.br", "global", "io", "tech"}
DISPOSABLE_DOMAINS = {
    "mailinator.com",
    "guerrillamail.com",
    "10minutemail.com",
    "tempmail.com",
    "trashmail.com",
    "yopmail.com",
    "maildrop.cc",
    "burnermail.io",
}
ROLE_BASED_USERS = {
    "admin",
    "support",
    "info",
    "contact",
    "noreply",
    "no-reply",
    "sales",
    "billing",
    "help",
    "webmaster",
}
KNOWN_SPAM_DOMAINS = {
    "mailinator.com",
    "tempmail.com",
    "10minutemail.com",
    "guerrillamail.com",
    "yopmail.com",
    "trashmail.com",
    "maildrop.cc",
    "getnada.com",
    "dispostable.com",
    "spam4.me",
}

# Exercise 2: URL Slug Generator
article_titles = [
    "10 Best Python Tips!",
    "How to Learn Data Science in 2024",
    "React vs Vue: Which Framework?",
    "My Journey to $100K/Year   ",
    "C++ vs C#: The Ultimate Guide!!!",
    "   Machine Learning Basics   ",
    "5 Ways to Improve Your Code (Today)",
    "AWS, Azure, or GCP?",
]

# Exercise 3: Password Strength Checker
passwords_to_check = [
    "password123",                    # Weak
    "P@ssw0rd",                       # Medium
    "MyStr0ng!Pass",                  # Strong
    "abc",                            # Very weak
    "Tr0ub4dor&3",                    # Strong
    "12345678",                       # Weak
    "Qwerty123!@#",                   # Medium-Strong
    "correcthorsebatterystaple",      # Weak (no numbers/symbols)
]

# Exercise 4: Text Summarizer
article_text = """
Artificial intelligence has transformed the technology landscape. Machine learning algorithms now power everything from recommendation systems to autonomous vehicles. Natural language processing enables computers to understand human text. Deep learning models can recognize images with superhuman accuracy. However, these advances come with ethical considerations. Bias in training data can lead to unfair outcomes. Privacy concerns arise when AI systems collect personal information. Transparency in AI decision-making remains a challenge. Researchers are working on explainable AI to address these issues. The future of AI depends on balancing innovation with responsibility.
"""

# Exercise 5: Phone Number Formatter
phone_numbers = [
    "1234567890",
    "123-456-7890",
    "(123) 456-7890",
    "123.456.7890",
    "+1 123 456 7890",
    "123 456 7890",
    "(123)456-7890",
    "1-123-456-7890",
]

# ============================================================================
# DATA PROCESSING
# ============================================================================

# Exercise 6: Sales Report Analyzer
transactions = [
    {"product": "Apple", "price": 1.20, "quantity": 5},
    {"product": "Banana", "price": 0.50, "quantity": 10},
    {"product": "Apple", "price": 1.20, "quantity": 3},
    {"product": "Orange", "price": 0.80, "quantity": 7},
    {"product": "Banana", "price": 0.50, "quantity": 5},
    {"product": "Grape", "price": 2.50, "quantity": 2},
    {"product": "Apple", "price": 1.20, "quantity": 8},
    {"product": "Orange", "price": 0.80, "quantity": 4},
    {"product": "Grape", "price": 2.50, "quantity": 6},
    {"product": "Banana", "price": 0.50, "quantity": 12},
]

# Exercise 7: Duplicate Transaction Detector
payment_transactions = [
    {"user_id": 101, "amount": 29.99, "timestamp": "2024-01-15 10:30:00"},
    {"user_id": 102, "amount": 15.50, "timestamp": "2024-01-15 10:30:05"},
    {"user_id": 101, "amount": 29.99, "timestamp": "2024-01-15 10:30:01"},  # Duplicate
    {"user_id": 103, "amount": 100.00, "timestamp": "2024-01-15 10:31:00"},
    {"user_id": 102, "amount": 15.50, "timestamp": "2024-01-15 10:30:06"},  # Duplicate
    {"user_id": 104, "amount": 45.00, "timestamp": "2024-01-15 10:32:00"},
    {"user_id": 101, "amount": 29.99, "timestamp": "2024-01-15 11:30:00"},  # Not duplicate (different time)
]

# Exercise 8: Inventory Management System
inventory = {
    "Laptop": {"stock": 15, "threshold": 5, "price": 999.99},
    "Mouse": {"stock": 3, "threshold": 10, "price": 25.99},
    "Keyboard": {"stock": 8, "threshold": 5, "price": 79.99},
    "Monitor": {"stock": 2, "threshold": 3, "price": 299.99},
    "Webcam": {"stock": 20, "threshold": 8, "price": 69.99},
}

sales_orders = [
    {"product": "Laptop", "quantity": 2},
    {"product": "Mouse", "quantity": 1},
    {"product": "Monitor", "quantity": 1},
    {"product": "Keyboard", "quantity": 3},
]

# Exercise 9: Grade Calculator
student_scores = [
    {"name": "Alice", "scores": [85, 92, 78, 90, 88]},
    {"name": "Bob", "scores": [72, 68, 75, 70, 73]},
    {"name": "Charlie", "scores": [95, 98, 92, 96, 94]},
    {"name": "Diana", "scores": [88, 85, 90, 87, 91]},
    {"name": "Eve", "scores": [65, 70, 68, 72, 69]},
    {"name": "Frank", "scores": [78, 82, 80, 79, 81]},
]

# Exercise 10: Time Series Data Cleaner
sensor_readings = [
    22.5, 23.1, 22.8, 23.0, 22.9, 150.0,  # 150.0 is outlier
    23.2, 22.7, 23.1, 22.6, 23.0, 22.8,
    -10.0,  # -10.0 is outlier
    23.3, 22.9, 23.1, 23.0, 22.7, 23.2,
    200.0,  # 200.0 is outlier
    22.8, 23.0, 22.9, 23.1, 22.7, 23.0,
]

# ============================================================================
# SEARCH & FILTER
# ============================================================================

# Exercise 11: Product Search with Filters
products = [
    {"name": "Laptop Pro", "price": 1299, "category": "Electronics", "rating": 4.5},
    {"name": "Coffee Maker", "price": 79, "category": "Appliances", "rating": 4.2},
    {"name": "Desk Chair", "price": 199, "category": "Furniture", "rating": 4.0},
    {"name": "Wireless Mouse", "price": 25, "category": "Electronics", "rating": 4.7},
    {"name": "Monitor 27\"", "price": 349, "category": "Electronics", "rating": 4.6},
    {"name": "Blender", "price": 59, "category": "Appliances", "rating": 3.9},
    {"name": "Bookshelf", "price": 149, "category": "Furniture", "rating": 4.3},
    {"name": "Keyboard", "price": 89, "category": "Electronics", "rating": 4.4},
    {"name": "Table Lamp", "price": 45, "category": "Furniture", "rating": 4.1},
    {"name": "Toaster", "price": 35, "category": "Appliances", "rating": 4.0},
]

# Exercise 12: Autocomplete System
dictionary_words = [
    "apple", "application", "apply", "appreciate", "approach",
    "banana", "band", "bank", "bar", "base",
    "cat", "car", "card", "care", "carry",
    "dog", "door", "down", "draw", "drive",
    "python", "programming", "project", "product", "produce",
]

# Exercise 13: Flight Price Finder
flights = [
    {"origin": "NYC", "dest": "LAX", "date": "2024-03-15", "price": 299},
    {"origin": "NYC", "dest": "LAX", "date": "2024-03-16", "price": 350},
    {"origin": "NYC", "dest": "LAX", "date": "2024-03-17", "price": 275},
    {"origin": "NYC", "dest": "SFO", "date": "2024-03-15", "price": 320},
    {"origin": "NYC", "dest": "LAX", "date": "2024-03-18", "price": 310},
    {"origin": "NYC", "dest": "LAX", "date": "2024-03-19", "price": 425},
    {"origin": "LAX", "dest": "NYC", "date": "2024-03-20", "price": 289},
]

# Exercise 14: Binary Search in Sorted Logs
log_entries = [
    {"timestamp": "2024-01-15 08:00:00", "level": "INFO", "message": "Server started"},
    {"timestamp": "2024-01-15 08:15:30", "level": "INFO", "message": "User login: alice"},
    {"timestamp": "2024-01-15 08:30:45", "level": "WARNING", "message": "High memory usage"},
    {"timestamp": "2024-01-15 09:00:00", "level": "INFO", "message": "Backup completed"},
    {"timestamp": "2024-01-15 09:30:15", "level": "ERROR", "message": "Database connection failed"},
    {"timestamp": "2024-01-15 10:00:00", "level": "INFO", "message": "System health check"},
    {"timestamp": "2024-01-15 10:30:20", "level": "INFO", "message": "User logout: bob"},
]

# Exercise 15: Recommendation System (Simple)
user_ratings = {
    "Alice": {"Movie1": 5, "Movie2": 3, "Movie3": 4, "Movie5": 5},
    "Bob": {"Movie1": 5, "Movie2": 4, "Movie4": 3, "Movie5": 5},
    "Charlie": {"Movie2": 2, "Movie3": 4, "Movie4": 5, "Movie6": 4},
    "Diana": {"Movie1": 5, "Movie3": 4, "Movie5": 5, "Movie6": 3},
    "Eve": {"Movie1": 4, "Movie2": 3, "Movie4": 4, "Movie6": 5},
}

# ============================================================================
# ALGORITHMS IN ACTION
# ============================================================================

# Exercise 16: Meeting Room Scheduler
meetings = [
    (9, 10),    # 9:00 - 10:00
    (10, 11),   # 10:00 - 11:00
    (11, 12),   # 11:00 - 12:00
    (9, 11),    # 9:00 - 11:00 (conflicts!)
    (14, 15),   # 2:00 - 3:00
    (15, 16),   # 3:00 - 4:00
    (14, 16),   # 2:00 - 4:00 (conflicts!)
]

# Exercise 17: Rate Limiter
api_requests = [
    {"user": "user1", "timestamp": "2024-01-15 10:00:00"},
    {"user": "user1", "timestamp": "2024-01-15 10:00:10"},
    {"user": "user1", "timestamp": "2024-01-15 10:00:20"},
    {"user": "user2", "timestamp": "2024-01-15 10:00:15"},
    {"user": "user1", "timestamp": "2024-01-15 10:00:30"},
    {"user": "user1", "timestamp": "2024-01-15 10:00:40"},
    {"user": "user1", "timestamp": "2024-01-15 10:00:50"},  # Might exceed limit
    {"user": "user1", "timestamp": "2024-01-15 10:01:05"},  # After 1 minute
]

# Exercise 18: Cache Implementation (LRU)
cache_operations = [
    ("put", "key1", "value1"),
    ("put", "key2", "value2"),
    ("get", "key1", None),
    ("put", "key3", "value3"),
    ("get", "key2", None),
    ("put", "key4", "value4"),  # If cache size is 3, key1 should be evicted
    ("get", "key1", None),       # Should miss
    ("get", "key3", None),
    ("get", "key4", None),
]

# Exercise 19: Playlist Shuffler
playlist = [
    {"title": "Song A", "artist": "Artist 1"},
    {"title": "Song B", "artist": "Artist 1"},
    {"title": "Song C", "artist": "Artist 2"},
    {"title": "Song D", "artist": "Artist 2"},
    {"title": "Song E", "artist": "Artist 3"},
    {"title": "Song F", "artist": "Artist 1"},
    {"title": "Song G", "artist": "Artist 3"},
    {"title": "Song H", "artist": "Artist 2"},
]

# Exercise 20: Markdown to HTML Converter
markdown_text = """
# Welcome to My Blog

This is a **bold statement** and this is *italic text*.

## About This Post

Here's some more text with **bold** and *italic* formatting.

### Features

This converter should handle:
- **Bold text**
- *Italic text*
- # Headers

Regular text should remain unchanged.
"""

# ============================================================================
# DATA VALIDATION & CLEANUP
# ============================================================================

# Exercise 21: CSV Data Validator
customer_data = [
    {"name": "John Doe", "email": "john@example.com", "phone": "123-456-7890", "age": "35"},
    {"name": "Jane Smith", "email": "invalid-email", "phone": "(555) 123-4567", "age": "28"},
    {"name": "", "email": "empty@test.com", "phone": "555-0000", "age": "45"},  # Empty name
    {"name": "Bob Wilson", "email": "bob@company.org", "phone": "555.123.4567", "age": "abc"},  # Invalid age
    {"name": "Alice Brown", "email": "alice@domain.com", "phone": "", "age": "31"},  # Empty phone
]

# Exercise 22: Credit Card Validator (Luhn Algorithm)
credit_cards = [
    "4532015112830366",      # Valid Visa
    "6011514433546201",      # Valid Discover
    "374245455400126",       # Valid Amex
    "4532015112830367",      # Invalid (changed last digit)
    "1234567890123456",      # Invalid
    "5425233430109903",      # Valid Mastercard
    "4532015112830360",      # Invalid
]

# Exercise 23: JSON API Response Parser
api_response = {
    "users": [
        {"id": 1, "name": "Alice", "email": "alice@example.com", "city": "New York"},
        {"id": 2, "name": "Bob", "email": "bob@example.com"},  # Missing city
        {"id": 3, "name": "Charlie", "city": "Los Angeles"},  # Missing email
        {"id": 4, "name": "Diana", "email": "diana@example.com", "city": "Chicago"},
    ],
    "status": "success",
    "total": 4
}

# Exercise 24: Data Deduplication Tool
customer_records = [
    {"name": "John Smith", "email": "john@example.com", "phone": "555-1234"},
    {"name": "John Smith", "email": "john@example.com", "phone": "555-1234"},  # Exact duplicate
    {"name": "Jon Smith", "email": "john@example.com", "phone": "555-1234"},  # Typo in name
    {"name": "Jane Doe", "email": "jane@example.com", "phone": "555-5678"},
    {"name": "John Smith", "email": "jsmith@example.com", "phone": "555-1234"},  # Different email
    {"name": "Jane Doe", "email": "jane@example.com", "phone": "(555) 567-8900"},  # Different phone format
]

# Exercise 25: Log File Analyzer
web_server_logs = [
    "192.168.1.1 - - [15/Jan/2024:10:30:00] GET /home HTTP/1.1 200",
    "192.168.1.2 - - [15/Jan/2024:10:30:05] GET /about HTTP/1.1 200",
    "192.168.1.1 - - [15/Jan/2024:10:30:10] GET /products HTTP/1.1 200",
    "192.168.1.3 - - [15/Jan/2024:10:30:15] GET /home HTTP/1.1 200",
    "192.168.1.2 - - [15/Jan/2024:10:30:20] GET /contact HTTP/1.1 404",
    "192.168.1.1 - - [15/Jan/2024:10:30:25] POST /api/data HTTP/1.1 500",
    "192.168.1.4 - - [15/Jan/2024:11:00:00] GET /home HTTP/1.1 200",
    "192.168.1.1 - - [15/Jan/2024:11:00:05] GET /products HTTP/1.1 200",
]

# ============================================================================
# PERFORMANCE & OPTIMIZATION
# ============================================================================

# Exercise 26: Image Filter (Brightness Adjustment)
image_pixels = [
    [100, 120, 110, 130, 140],
    [90, 100, 95, 105, 115],
    [80, 85, 90, 95, 100],
    [110, 115, 120, 125, 130],
    [95, 100, 105, 110, 115],
]

# Exercise 27: Compression Simulator (Run-Length Encoding)
strings_to_compress = [
    "aaabbbcc",
    "wwwwaaadexxxxxx",
    "abcdef",  # No compression benefit
    "aaaaaaaaaa",
    "aabbccaabbcc",
]

# Exercise 28: Social Network Friend Suggestions
friendships = {
    "Alice": ["Bob", "Charlie", "Diana"],
    "Bob": ["Alice", "Eve", "Frank"],
    "Charlie": ["Alice", "Diana", "George"],
    "Diana": ["Alice", "Charlie"],
    "Eve": ["Bob", "Frank"],
    "Frank": ["Bob", "Eve", "George"],
    "George": ["Charlie", "Frank"],
}

# Exercise 29: Task Scheduler with Dependencies
tasks_with_dependencies = {
    "Task_A": [],
    "Task_B": ["Task_A"],
    "Task_C": ["Task_A"],
    "Task_D": ["Task_B", "Task_C"],
    "Task_E": ["Task_C"],
    "Task_F": ["Task_D", "Task_E"],
}

# Exercise 30: Stock Portfolio Tracker
portfolio = {
    "AAPL": {"shares": 10, "purchase_price": 150.00},
    "GOOGL": {"shares": 5, "purchase_price": 2800.00},
    "MSFT": {"shares": 15, "purchase_price": 300.00},
    "TSLA": {"shares": 8, "purchase_price": 700.00},
}

current_prices = {
    "AAPL": 175.50,
    "GOOGL": 2950.00,
    "MSFT": 350.00,
    "TSLA": 650.00,
}

# ============================================================================
# USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    print("Mock Data Loaded Successfully!")
    print("\nSample Data Preview:")
    print(f"- {len(emails_to_validate)} emails to validate")
    print(f"- {len(transactions)} sales transactions")
    print(f"- {len(products)} products in catalog")
    print(f"- {len(flights)} flights to search")
    print(f"- {len(meetings)} meetings to schedule")
    print(f"- Portfolio tracking {len(portfolio)} stocks")
    print("\nAll mock data is ready for your exercises!")