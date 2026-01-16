# 🚀 Complaint Management Backend System

Complete Django + Django REST Framework backend system for managing complaints with production-ready code, clean architecture, and comprehensive documentation.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation & Setup](#installation--setup)
- [API Documentation](#api-documentation)
- [Example Requests & Responses](#example-requests--responses)
- [Architecture Explanation](#architecture-explanation)
- [Interview Questions & Answers](#interview-questions--answers)

---

## 🎯 Project Overview

Yeh ek complete backend system hai jahan:
- **Users** complaint submit kar sakte hain
- **Admins** complaints ko track, update, aur manage kar sakte hain
- **APIs** RESTful standards follow karti hain
- **Code** production-ready aur maintainable hai

---

## ✨ Features

✅ **Complete CRUD Operations** - Create, Read, Update, Delete complaints  
✅ **Advanced Filtering** - Filter by status, priority, category  
✅ **Search Functionality** - Search across multiple fields  
✅ **Pagination** - Efficient data loading  
✅ **File Upload** - Support for attachments (PDF, DOC, Images)  
✅ **Validation** - Email, phone, file type & size validation  
✅ **Auto-generated IDs** - Unique complaint IDs  
✅ **Status Management** - Dedicated endpoint for status updates  
✅ **Clean Architecture** - Separated models, serializers, views, URLs  

---

## 🛠 Tech Stack

- **Django 5.1.3+** - Web framework (Python 3.13 compatible)
- **Django REST Framework 3.15.0+** - API framework
- **django-filter 24.0+** - Advanced filtering
- **Python 3.13** - Programming language ✅
- **SQLite** - Database (easily switchable to PostgreSQL)

---

## 📦 Installation & Setup

### Step 1: Virtual Environment Setup

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Database Migration

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### Step 4: Create Superuser (Optional - for Admin Panel)

```bash
python manage.py createsuperuser
```

### Step 5: Run Server

```bash
python manage.py runserver
```

Server **http://127.0.0.1:8000/** pe chalega.

---

## 📚 API Documentation

### Base URL
```
http://127.0.0.1:8000/api/
```

### Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/complaints/` | Create new complaint |
| GET | `/api/complaints/` | List all complaints (with filters) |
| GET | `/api/complaints/{complaint_id}/` | Get single complaint |
| PATCH | `/api/complaints/{complaint_id}/` | Update complaint |
| PATCH | `/api/complaints/{complaint_id}/status/` | Update status only |
| DELETE | `/api/complaints/{complaint_id}/` | Delete complaint |

---

## 📝 Example Requests & Responses

### 1. Create Complaint (POST)

**Request:**
```http
POST /api/complaints/
Content-Type: application/json

{
  "user_name": "Rahul Jain",
  "user_email": "rahul@gmail.com",
  "user_phone": "9876543210",
  "complaint_category": "Service",
  "complaint_title": "Internet not working",
  "complaint_description": "Internet has been down since morning. Unable to work.",
  "priority": "High",
  "status": "Pending"
}
```

**Success Response (201 Created):**
```json
{
  "status": "success",
  "message": "Complaint created successfully.",
  "data": {
    "complaint_id": "CMP202601010001",
    "user_name": "Rahul Jain",
    "user_email": "rahul@gmail.com",
    "user_phone": "9876543210",
    "complaint_category": "Service",
    "complaint_title": "Internet not working",
    "complaint_description": "Internet has been down since morning. Unable to work.",
    "priority": "High",
    "status": "Pending",
    "attachment": null,
    "created_at": "2026-01-01 10:30:00",
    "updated_at": "2026-01-01 10:30:00"
  }
}
```

**Error Response (400 Bad Request):**
```json
{
  "status": "error",
  "message": "Validation failed.",
  "errors": {
    "user_email": ["Invalid email format."],
    "user_phone": ["Phone number should be between 10 and 15 digits."]
  }
}
```

---

### 2. List All Complaints (GET)

**Request:**
```http
GET /api/complaints/?status=Pending&priority=High&page=1
```

**Success Response (200 OK):**
```json
{
  "count": 25,
  "next": "http://127.0.0.1:8000/api/complaints/?page=2",
  "previous": null,
  "results": [
    {
      "complaint_id": "CMP202601010001",
      "user_name": "Rahul Jain",
      "user_email": "rahul@gmail.com",
      "complaint_title": "Internet not working",
      "complaint_category": "Service",
      "priority": "High",
      "status": "Pending",
      "created_at": "2026-01-01 10:30:00"
    },
    {
      "complaint_id": "CMP202601010002",
      "user_name": "Priya Sharma",
      "user_email": "priya@gmail.com",
      "complaint_title": "Billing issue",
      "complaint_category": "Billing",
      "priority": "Medium",
      "status": "Pending",
      "created_at": "2026-01-01 11:00:00"
    }
  ]
}
```

**Query Parameters:**
- `status` - Filter by status (Pending, In-Progress, Resolved, Closed)
- `priority` - Filter by priority (Low, Medium, High)
- `complaint_category` - Filter by category (Service, Product, Billing, Other)
- `search` - Search in title, description, user_name, email
- `ordering` - Sort by field (e.g., `?ordering=-created_at` for newest first)
- `page` - Page number for pagination

---

### 3. Get Single Complaint (GET)

**Request:**
```http
GET /api/complaints/CMP202601010001/
```

**Success Response (200 OK):**
```json
{
  "status": "success",
  "data": {
    "complaint_id": "CMP202601010001",
    "user_name": "Rahul Jain",
    "user_email": "rahul@gmail.com",
    "user_phone": "9876543210",
    "complaint_category": "Service",
    "complaint_title": "Internet not working",
    "complaint_description": "Internet has been down since morning. Unable to work.",
    "priority": "High",
    "status": "Pending",
    "attachment": null,
    "created_at": "2026-01-01 10:30:00",
    "updated_at": "2026-01-01 10:30:00"
  }
}
```

**Error Response (404 Not Found):**
```json
{
  "detail": "Not found."
}
```

---

### 4. Update Complaint Status (PATCH)

**Request:**
```http
PATCH /api/complaints/CMP202601010001/status/
Content-Type: application/json

{
  "status": "In-Progress"
}
```

**Success Response (200 OK):**
```json
{
  "status": "success",
  "message": "Complaint status updated successfully.",
  "data": {
    "complaint_id": "CMP202601010001",
    "user_name": "Rahul Jain",
    "user_email": "rahul@gmail.com",
    "user_phone": "9876543210",
    "complaint_category": "Service",
    "complaint_title": "Internet not working",
    "complaint_description": "Internet has been down since morning. Unable to work.",
    "priority": "High",
    "status": "In-Progress",
    "attachment": null,
    "created_at": "2026-01-01 10:30:00",
    "updated_at": "2026-01-01 12:45:00"
  }
}
```

**Error Response (400 Bad Request):**
```json
{
  "status": "error",
  "message": "Validation failed.",
  "errors": {
    "status": ["Invalid status. Valid statuses are: Pending, In-Progress, Resolved, Closed"]
  }
}
```

---

### 5. Update Complaint (PATCH)

**Request:**
```http
PATCH /api/complaints/CMP202601010001/
Content-Type: application/json

{
  "priority": "High",
  "complaint_description": "Internet has been down since morning. Unable to work. This is urgent."
}
```

**Success Response (200 OK):**
```json
{
  "status": "success",
  "message": "Complaint updated successfully.",
  "data": {
    "complaint_id": "CMP202601010001",
    "user_name": "Rahul Jain",
    "user_email": "rahul@gmail.com",
    "user_phone": "9876543210",
    "complaint_category": "Service",
    "complaint_title": "Internet not working",
    "complaint_description": "Internet has been down since morning. Unable to work. This is urgent.",
    "priority": "High",
    "status": "Pending",
    "attachment": null,
    "created_at": "2026-01-01 10:30:00",
    "updated_at": "2026-01-01 13:00:00"
  }
}
```

---

### 6. Delete Complaint (DELETE)

**Request:**
```http
DELETE /api/complaints/CMP202601010001/
```

**Success Response (200 OK):**
```json
{
  "status": "success",
  "message": "Complaint deleted successfully."
}
```

---

## 🏗 Architecture Explanation

### Project Structure

```
complaint_system/
├── complaint_system/          # Main project folder
│   ├── settings.py            # Django settings
│   ├── urls.py                # Main URL configuration
│   └── wsgi.py                # WSGI config
│
├── complaints/                # Complaints app
│   ├── models.py             # Database models
│   ├── serializers.py        # API serializers
│   ├── views.py              # API views/viewsets
│   ├── urls.py               # App URLs
│   └── admin.py              # Admin panel config
│
├── manage.py                  # Django management script
├── requirements.txt           # Dependencies
└── README.md                  # Documentation
```

### Flow Explanation (Simple Hinglish)

#### 1. **Request Aata Hai**
```
User → API Request → Django → URL Router → View
```

#### 2. **View Process Karta Hai**
```
View → Serializer (Validation) → Model (Database) → Response
```

#### 3. **Step-by-Step Flow**

**Example: Complaint Create Karna**

1. **User Request Bhejta Hai**
   - POST request `/api/complaints/` pe
   - JSON data ke saath

2. **URL Router**
   - `complaints/urls.py` mein route match hota hai
   - `ComplaintViewSet` ko forward karta hai

3. **ViewSet**
   - `create()` method call hota hai
   - `ComplaintSerializer` ko data pass karta hai

4. **Serializer**
   - Data validate karta hai:
     - Email format check
     - Phone number check
     - Required fields check
   - Agar valid hai, toh model ko data pass karta hai

5. **Model**
   - Database mein save hota hai
   - Auto timestamps set hote hain
   - Complaint ID generate hota hai (agar nahi diya)

6. **Response**
   - Success response with created data
   - Ya error response with validation errors

---

## 💡 Interview Questions & Answers

### Q1: Django mein Model, Serializer, aur View ka kaam kya hai?

**Answer:**
- **Model**: Database table define karta hai. Fields, relationships, validations define karte hain.
- **Serializer**: API requests/responses ko handle karta hai. Data validation, conversion (JSON ↔ Python objects) karta hai.
- **View**: Business logic handle karta hai. HTTP requests receive karke responses return karta hai.

### Q2: ViewSet vs View mein kya difference hai?

**Answer:**
- **View**: Ek specific action handle karta hai (e.g., create complaint)
- **ViewSet**: Multiple related actions handle karta hai (CRUD operations). DRF router automatically URLs generate karta hai.

**Example:**
```python
# View - manually URL define karni padti hai
class CreateComplaintView(APIView):
    def post(self, request):
        # Create logic

# ViewSet - automatic URLs
class ComplaintViewSet(viewsets.ModelViewSet):
    # Automatically provides: list, create, retrieve, update, delete
```

### Q3: Serializer mein validation kaise karte hain?

**Answer:**
1. **Field-level validation**: `validate_<field_name>()` method
2. **Object-level validation**: `validate()` method
3. **Built-in validators**: `EmailField`, `FileExtensionValidator`, etc.

**Example:**
```python
def validate_user_email(self, value):
    if not re.match(email_pattern, value):
        raise ValidationError("Invalid email")
    return value.lower()
```

### Q4: Pagination kaise implement kiya?

**Answer:**
- `settings.py` mein `DEFAULT_PAGINATION_CLASS` set kiya
- ViewSet mein `paginate_queryset()` automatically call hota hai
- Response mein `count`, `next`, `previous`, `results` fields aate hain

### Q5: Filtering aur Search kaise implement kiya?

**Answer:**
- **django-filter**: `filterset_fields` se exact matching
- **DRF SearchFilter**: `search_fields` se multiple fields mein search
- **DRF OrderingFilter**: `ordering_fields` se sorting

**Example:**
```python
filterset_fields = ['status', 'priority']  # ?status=Pending&priority=High
search_fields = ['complaint_title', 'user_name']  # ?search=internet
```

### Q6: Production mein kya changes karne chahiye?

**Answer:**
1. **Security**: `DEBUG = False`, `SECRET_KEY` environment variable se
2. **Database**: SQLite se PostgreSQL switch karo
3. **Authentication**: `AllowAny` se `IsAuthenticated` switch karo
4. **CORS**: Frontend ke liye `django-cors-headers` add karo
5. **Static Files**: `whitenoise` ya nginx use karo
6. **Server**: `gunicorn` + nginx use karo

---

## 🧪 Testing APIs

### Using cURL

```bash
# Create Complaint
curl -X POST http://127.0.0.1:8000/api/complaints/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "Rahul Jain",
    "user_email": "rahul@gmail.com",
    "user_phone": "9876543210",
    "complaint_category": "Service",
    "complaint_title": "Internet not working",
    "complaint_description": "Internet down",
    "priority": "High"
  }'

# List Complaints
curl http://127.0.0.1:8000/api/complaints/

# Get Single Complaint
curl http://127.0.0.1:8000/api/complaints/CMP202601010001/

# Update Status
curl -X PATCH http://127.0.0.1:8000/api/complaints/CMP202601010001/status/ \
  -H "Content-Type: application/json" \
  -d '{"status": "In-Progress"}'
```

### Using Postman

1. Import collection (create manually)
2. Set base URL: `http://127.0.0.1:8000/api/`
3. Test all endpoints

---

## 📊 Database Schema

### Complaint Table

| Field | Type | Constraints |
|-------|------|-------------|
| complaint_id | CharField(50) | UNIQUE, INDEXED |
| user_name | CharField(100) | Required |
| user_email | EmailField(255) | Required, INDEXED |
| user_phone | CharField(15) | Required |
| complaint_category | CharField(20) | Choices, INDEXED |
| complaint_title | CharField(200) | Required |
| complaint_description | TextField | Required |
| priority | CharField(10) | Choices, INDEXED |
| status | CharField(20) | Choices, INDEXED |
| attachment | FileField | Optional |
| created_at | DateTimeField | Auto, INDEXED |
| updated_at | DateTimeField | Auto |

---

## 🎓 Learning Points for Freshers

1. **MVC Pattern**: Django MVT (Model-View-Template) follow karta hai
2. **REST API**: RESTful principles follow karo (GET, POST, PATCH, DELETE)
3. **Validation**: Always validate user input
4. **Error Handling**: Proper error messages return karo
5. **Code Organization**: Models, Serializers, Views alag files mein
6. **Documentation**: Code mein comments add karo
7. **Security**: Never trust user input, always validate

---

## 🚀 Next Steps

1. Add authentication (JWT tokens)
2. Add user roles (Admin, User)
3. Add email notifications
4. Add complaint comments/notes
5. Add analytics dashboard
6. Add file upload to cloud storage (AWS S3)

---

## 📞 Support

Agar koi doubt hai ya issue aaye, toh:
1. Code comments padho
2. Django documentation check karo
3. DRF documentation check karo

---

**Made with ❤️ for Learning Django Backend Development**

