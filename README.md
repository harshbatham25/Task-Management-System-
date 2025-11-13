# Task Management System

A comprehensive task management system with both RESTful API and Command-Line Interface (CLI) built using Flask and SQLite.

## 🌟 Features

- ✅ **RESTful API** for task management with full CRUD operations
- ✅ **Command-Line Interface (CLI)** for terminal-based operations
- ✅ **Advanced Filtering** by ID, status, priority, and title
- ✅ **SQLite Database** for persistent data storage
- ✅ **Input Validation** and comprehensive error handling
- ✅ **Batch Operations** - Delete multiple tasks at once
- ✅ **ISO 8601 DateTime** support for due dates

---

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

---

## 🚀 Installation

### 1. Clone the Project

```bash
github_link = https://github.com/harshbatham25/Task-Management-System-.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

The following packages will be installed:
- **Flask** - Web framework for the API
- **Flask-SQLAlchemy** - ORM for database operations
- **click** - CLI framework
- **requests** - HTTP library for CLI to communicate with API
- **tabulate** - Pretty table formatting for CLI output

---

## 🏃 Running the Application

### Start the API Server

**Important**: The API server must be running for both API and CLI operations.

```bash
python3 app.py
```

The server will start on `http://localhost:5000`

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**Keep this terminal running** while using the API or CLI.

---

## 📡 API Documentation

### Base URL
```
http://localhost:5000
```

All API requests should be sent to this base URL with the appropriate endpoint.

---

### 1. **Create Task**

**Endpoint:** `POST /add_tasks`

**Description:** Create a new task in the system.

**Headers:**
```
Content-Type: application/json
```

**Request Body (JSON):**
```json
{
  "title": "Complete project documentation",
  "description": "Write comprehensive README and API docs",
  "priority": "high",
  "due_date": "2025-12-31T23:59:59"
}
```

**Field Details:**

|     Field     | Type   | Required |         Description        | Valid Values                                |
|---------------|--------|----------|----------------------------|---------------------------------------------|
| `title`       | String | ✅ Yes   | Task title (max 100 chars) | Any string                                  |
| `description` | String | ❌ No    | Detailed description       | Any string                                  |
| `priority`    | String | ❌ No    | Task priority level        | `low`, `medium`, `high` (default: `medium`) |
| `due_date`    | String | ✅ Yes   | Task deadline in ISO format| ISO 8601 format: `YYYY-MM-DDTHH:MM:SS`      |

**Success Response (201 Created):**
```json
{
  "message": "Task created successfully",
  "task_id": 1
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "title is required"
}
```
OR
```json
{
  "error": "Invalid due_date format. Use ISO format (e.g., 2025-11-12T10:00:00)"
}
```

**Postman Example:**
1. Method: `POST`
2. URL: `http://localhost:5000/add_tasks`
3. Headers: Add `Content-Type: application/json`
4. Body: Select `raw` and `JSON`, paste the request body above
5. Click **Send**

---

### 2. **Get Tasks (List/Filter)**

**Endpoint:** `GET /get_tasks`

**Description:** Retrieve all tasks or filter by specific criteria.

**Query Parameters (All Optional):**

| Parameter | Type    |                    Description                    | Example          |
|-----------|---------|---------------------------------------------------|------------------|
| `id`      | Integer | Filter by specific task ID                        | `?id=1`          |
| `status`  | String  | Filter by task status                             | `?status=pending`|
| `priority`| String  | Filter by priority level                          | `?priority=high` |
| `title`   | String  | Search by title (case-insensitive, partial match) | `?title=project` |

**Valid Values:**
- **status**: `pending`, `completed`, `in process`
- **priority**: `low`, `medium`, `high`

**Examples:**

|      Use Case      |                           URL                                  |
|--------------------|----------------------------------------------------------------|
| Get all tasks      | `http://localhost:5000/get_tasks`                              |
| Get task by ID     | `http://localhost:5000/get_tasks?id=1`                         |
| Filter by status   | `http://localhost:5000/get_tasks?status=pending`               |
| Filter by priority | `http://localhost:5000/get_tasks?priority=high`                |
| Multiple filters   | `http://localhost:5000/get_tasks?status=pending&priority=high` |
| Search by title    | `http://localhost:5000/get_tasks?title=documentation`          |

**Success Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Complete project documentation",
    "description": "Write comprehensive README and API docs",
    "status": "pending",
    "priority": "high",
    "created_date": "2025-11-13T10:30:00",
    "due_date": "2025-12-31T23:59:59"
  },
  {
    "id": 2,
    "title": "Fix authentication bug",
    "description": "Resolve login timeout issue",
    "status": "completed",
    "priority": "medium",
    "created_date": "2025-11-12T14:20:00",
    "due_date": "2025-11-15T18:00:00"
  }
]
```

**Response when no tasks found:**
```json
[]
```

**Postman Example:**
1. Method: `GET`
2. URL: `http://localhost:5000/get_tasks?status=pending&priority=high`
3. Click **Send**

---

### 3. **Update Task**

**Endpoint:** `PUT /update_tasks/<task_id>`

**Description:** Update an existing task. Only provided fields will be updated.

**URL Parameters:**
- `<task_id>`: Integer - The ID of the task to update

**Headers:**
```
Content-Type: application/json
```

**Request Body (JSON) - All fields are optional:**
```json
{
  "title": "Updated task title",
  "description": "Updated description",
  "status": "completed",
  "priority": "low",
  "due_date": "2025-11-30T12:00:00"
}
```

**Field Details:**

|     Field     | Type   | Required | Valid Values                         |
|---------------|--------|----------|--------------------------------------|
| `title`       | String | ❌ No    | Any string (max 100 chars)           |
| `description` | String | ❌ No    | Any string                           |
| `status`      | String | ❌ No    | `pending`, `completed`, `in process` |
| `priority`    | String | ❌ No    | `low`, `medium`, `high`              |
| `due_date`    | String | ❌ No    | ISO format or `null` to remove       |

**Examples:**

| Scenario                   |                                 Request Body                                      |
|----------------------------|-----------------------------------------------------------------------------------|
| Mark as completed          | `{"status": "completed"}`                                                         |
| Change priority only       | `{"priority": "high"}`                                                            |
| Update multiple fields     | `{"status": "in process", "priority": "high", "due_date": "2025-12-01T10:00:00"}` |
| Update title & description | `{"title": "New Title", "description": "New description"}`                        |

**Success Response (200 OK):**
```json
{
  "id": 1,
  "title": "Updated task title",
  "description": "Updated description",
  "status": "completed",
  "priority": "low",
  "created_date": "2025-11-13T10:30:00",
  "due_date": "2025-11-30T12:00:00"
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "404 Not Found: The requested URL was not found on the server."
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Invalid status"
}
```

**Postman Example:**
1. Method: `PUT`
2. URL: `http://localhost:5000/update_tasks/1`
3. Headers: Add `Content-Type: application/json`
4. Body: Select `raw` and `JSON`, example: `{"status": "completed"}`
5. Click **Send**

---

### 4. **Delete Tasks**

**Endpoint:** `DELETE /rm_tasks`

**Description:** Delete one or more tasks by providing their IDs.

**Headers:**
```
Content-Type: application/json
```

**Request Body (JSON):**
```json
{
  "ids": [1, 2, 3]
}
```

**Field Details:**

| Field |           Type            | Required |                          Description                           |
|-------|---------------------------|----------|----------------------------------------------------------------|
| `ids` | Array of Integers/Strings | ✅ Yes   | List of task IDs to delete. Can be integers or numeric strings |

**Examples:**

|       Scenario        |        Request Body        |
|-----------------------|----------------------------|
| Delete single task    | `{"ids": [1]}`             |
| Delete multiple tasks | `{"ids": [1, 2, 3, 4, 5]}` |
| IDs as strings        | `{"ids": ["1", "2", "3"]}` |
| Mixed format          | `{"ids": [1, "2", 3]}`     |

**Success Response (200 OK):**
```json
{
  "message": "Tasks deleted successfully"
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "ids must be a list of integers"
}
```
OR
```json
{
  "error": "No valid IDs provided"
}
```

**Note:** If some IDs don't exist in the database, they are simply ignored. The operation succeeds for valid IDs.

**Postman Example:**
1. Method: `DELETE`
2. URL: `http://localhost:5000/rm_tasks`
3. Headers: Add `Content-Type: application/json`
4. Body: Select `raw` and `JSON`, paste: `{"ids": [1, 2, 3]}`
5. Click **Send**

---

## 💻 CLI Usage

The CLI provides a convenient way to interact with the task management system from your terminal.

**Prerequisites:** Make sure the API server is running (`python3 app.py`) before using CLI commands.

### Get Help

```bash
python3 cli.py --help
```

View help for a specific command:
```bash
python3 cli.py <command> --help
```

---

### 1. **Add Task**

**Command:**
```bash
python3 cli.py add [OPTIONS]
```

**Required Options:**
- `-t, --title TEXT` - Task title (required)
- `-dd, --due-date TEXT` - Due date in ISO format (required)

**Optional Options:**
- `-d, --description TEXT` - Task description (default: empty)
- `-p, --priority [low|medium|high]` - Task priority (default: medium)

**Examples:**

```bash
# Basic task with required fields
python3 cli.py add -t "Buy groceries" -dd "2025-11-15T18:00:00"

# Task with all fields
python3 cli.py add -t "Complete project" -d "Finish the Flask API project" -p high -dd "2025-12-31T23:59:59"

# Task with medium priority (default)
python3 cli.py add -t "Review code" -d "Review PR" -dd "2025-11-20T10:00:00"
```

**Output:**
```
✓ Task created successfully
Task ID: 1
```

---

### 2. **List Tasks**

**Command:**
```bash
python3 cli.py list [OPTIONS]
```

**Optional Filters:**
- `-i, --id INTEGER` - Filter by task ID
- `-s, --status [pending|completed|in process]` - Filter by status
- `-p, --priority [low|medium|high]` - Filter by priority
- `-t, --title TEXT` - Search by title (partial match)

**Examples:**

```bash
# List all tasks
python3 cli.py list

# Filter by status
python3 cli.py list -s pending

# Filter by priority
python3 cli.py list -p high

# Combine multiple filters
python3 cli.py list -s pending -p high

# Search by title
python3 cli.py list -t "project"

# Get specific task by ID
python3 cli.py list -i 1
```

**Output:**
```
+----+--------------------------------+------------------------------------------+-----------+----------+---------------------+---------------------+
| ID | Title                          | Description                              | Status    | Priority | Created             | Due Date            |
+====+================================+==========================================+===========+==========+=====================+=====================+
|  1 | Complete project documentation | Write comprehensive README and API docs  | pending   | high     | 2025-11-13T10:30:00 | 2025-12-31T23:59:59 |
|  2 | Fix authentication bug         | Resolve login timeout issue              | completed | medium   | 2025-11-12T14:20:00 | 2025-11-15T18:00:00 |
+----+--------------------------------+------------------------------------------+-----------+----------+---------------------+---------------------+

Total tasks: 2
```

---

### 3. **View Task Details**

**Command:**
```bash
python3 cli.py view <task_id>
```

**Arguments:**
- `<task_id>` - The ID of the task to view (required)

**Examples:**

```bash
# View task with ID 1
python3 cli.py view 1

# View task with ID 5
python3 cli.py view 5
```

**Output:**
```
==================================================
Task ID: 1
==================================================

Title:          Complete project documentation
Description:    Write comprehensive README and API docs
Status:         pending
Priority:       high
Created:        2025-11-13T10:30:00
Due Date:       2025-12-31T23:59:59
==================================================
```

---

### 4. **Update Task**

**Command:**
```bash
python3 cli.py update <task_id> [OPTIONS]
```

**Arguments:**
- `<task_id>` - The ID of the task to update (required)

**Optional Fields (at least one required):**
- `-t, --title TEXT` - Update task title
- `-d, --description TEXT` - Update description
- `-s, --status [pending|completed|in process]` - Update status
- `-p, --priority [low|medium|high]` - Update priority
- `-dd, --due-date TEXT` - Update due date (ISO format)

**Examples:**

```bash
# Mark task as completed
python3 cli.py update 1 -s completed

# Change priority
python3 cli.py update 2 -p high

# Update multiple fields
python3 cli.py update 1 -s "in process" -p high -dd "2025-12-01T10:00:00"

# Update title and description
python3 cli.py update 3 -t "New Title" -d "New description text"

# Change only the due date
python3 cli.py update 1 -dd "2025-11-25T15:00:00"
```

**Output:**
```
✓ Task 1 updated successfully

Updated Task:
  Title: Complete project documentation
  Description: Write comprehensive README and API docs
  Status: completed
  Priority: high
  Due Date: 2025-12-31T23:59:59
```

---

### 5. **Delete Tasks**

**Command:**
```bash
python3 cli.py delete <task_id> [<task_id2> <task_id3> ...]
```

**Arguments:**
- `<task_id>` - One or more task IDs to delete (space-separated)

**Note:** This command will ask for confirmation before deleting.

**Examples:**

```bash
# Delete single task
python3 cli.py delete 1

# Delete multiple tasks
python3 cli.py delete 1 2 3

# Delete many tasks at once
python3 cli.py delete 5 10 15 20 25
```

**Output:**
```
Are you sure you want to delete the task(s)? [y/N]: y
✓ Tasks deleted successfully
```

If you cancel:
```
Are you sure you want to delete the task(s)? [y/N]: n
Deletion cancelled.
```

---

## 📊 Task Field Reference

|       Field       |   Type   |        Description               |                       Constraints                          |
|-------------------|----------|----------------------------------|------------------------------------------------------------|
| **id**            | Integer  | Auto-generated unique identifier | Auto-increment, Primary Key                                |
| **title**         | String   | Task title/name                  | Required, Max 100 characters                               |
| **description**   | Text     | Detailed task description        | Optional, No length limit                                  |
| **status**        | String   | Current task status              | Must be: `pending` (default), `completed`, or `in process` |
| **priority**      | String   | Task priority level              | Must be: `low`, `medium` (default), or `high`              |
| **created_date**  | DateTime | Timestamp when task was created  | Auto-generated on creation                                 |
| **due_date**      | DateTime | Task deadline                    | Required, ISO 8601 format                                  |

---

## 🔍 Common Use Cases

### Scenario 1: Create and Track a Task
```bash
# Create task
python3 cli.py add -t "Write unit tests" -d "Add tests for API endpoints" -p high -dd "2025-11-20T17:00:00"

# View it
python3 cli.py view 1

# Mark as in progress
python3 cli.py update 1 -s "in process"

# Mark as completed
python3 cli.py update 1 -s completed
```

### Scenario 2: Find High Priority Pending Tasks
```bash
# Using CLI
python3 cli.py list -s pending -p high

# Using API (Postman)
GET http://localhost:5000/get_tasks?status=pending&priority=high
```

### Scenario 3: Bulk Delete Completed Tasks
```bash
# First, list completed tasks to get their IDs
python3 cli.py list -s completed

# Delete them
python3 cli.py delete 2 5 7 9
```

---

## 🐛 Error Handling

### Common Errors

|           Error           |          Cause         |                  Solution                    |
|---------------------------|------------------------|----------------------------------------------|
| `Connection refused`      | API server not running | Start the server: `python3 app.py`           |
| `Invalid due_date format` | Wrong date format      | Use ISO format: `YYYY-MM-DDTHH:MM:SS`        |
| `title is required`       | Missing title field    | Provide a title in request                   |
| `Invalid status`          | Wrong status value     | Use: `pending`, `completed`, or `in process` |
| `404 Not Found`           | Task ID doesn't exist  | Check task exists with `list` command        |

---

## 📁 Project Structure

```
pyassesment/
├── apis/
│   └── apis.py              # API route handlers (Blueprint)
├── database/
│   ├── config.py            # Database configuration
│   └── models/
│       └── table_models.py  # Task model definition
├── app.py                   # Flask app initialization & entry point
├── cli.py                   # Command-line interface tool
├── test.db                  # SQLite database file (auto-created)
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

---

## 📝 Assumptions & Design Decisions

1. **Database Location**: SQLite database (`test.db`) is stored in the project root directory
2. **Default Values**: 
   - Priority defaults to `medium` if not specified
   - Status defaults to `pending` for new tasks
3. **Date Format**: All dates use ISO 8601 format (`YYYY-MM-DDTHH:MM:SS`) for consistency
4. **Created Date**: Automatically set to current timestamp when task is created
5. **Partial Title Search**: The title filter in GET requests uses case-insensitive partial matching
6. **Delete Behavior**: Deleting non-existent task IDs doesn't raise errors (silently ignored)
7. **API Server Required**: CLI requires the API server to be running as it communicates via HTTP
8. **Port**: API runs on port 5000 by default (can be changed in `app.py`)

---

## 🔧 Development

### Running in Debug Mode

The application runs in debug mode by default (see `app.py`). This provides:
- Auto-reload on code changes
- Detailed error messages
- Interactive debugger

For production, change `debug=True` to `debug=False` in `app.py`.

### Database Reset

To reset the database:
```bash
rm test.db
python3 app.py  # Database will be recreated automatically
```

---

## 📦 Requirements

See `requirements.txt` for all dependencies:
- Flask
- Flask-SQLAlchemy
- click
- requests
- tabulate

---

## 🎯 Quick Start Guide

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the server:**
   ```bash
   python3 app.py
   ```

3. **In a new terminal, create a task:**
   ```bash
   python3 cli.py add -t "My First Task" -p high -dd "2025-12-01T10:00:00"
   ```

4. **List all tasks:**
   ```bash
   python3 cli.py list
   ```

5. **Or use Postman:**
   - POST to `http://localhost:5000/add_tasks` with JSON body
   - GET from `http://localhost:5000/get_tasks`

---

## 📞 Support

For issues or questions:
1. Check the error message and refer to the Error Handling section
2. Ensure the API server is running
3. Verify your JSON syntax for API requests
4. Check that date formats follow ISO 8601 standard

---

**Happy Task Managing! 🚀**