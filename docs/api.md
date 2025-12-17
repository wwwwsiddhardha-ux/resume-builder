# API Documentation for Resume Builder Application

## Overview
This document provides an overview of the API endpoints available in the Resume Builder application. The API is designed to facilitate user authentication, resume management, task management, progress tracking, scheduling, and recommendations.

## Base URL
The base URL for the API is:
```
http://localhost:8000/api/v1
```

## Authentication Endpoints

### Register User
- **Endpoint:** `/auth/register`
- **Method:** `POST`
- **Description:** Register a new user.
- **Request Body:**
  ```json
  {
    "username": "string",
    "email": "string",
    "password": "string"
  }
  ```
- **Response:**
  - **201 Created:** User registered successfully.
  - **400 Bad Request:** Validation errors.

### Login User
- **Endpoint:** `/auth/login`
- **Method:** `POST`
- **Description:** Authenticate a user and return a token.
- **Request Body:**
  ```json
  {
    "email": "string",
    "password": "string"
  }
  ```
- **Response:**
  - **200 OK:** Returns a token.
  - **401 Unauthorized:** Invalid credentials.

### Get User Profile
- **Endpoint:** `/auth/profile`
- **Method:** `GET`
- **Description:** Retrieve the authenticated user's profile.
- **Headers:**
  - `Authorization: Bearer <token>`
- **Response:**
  - **200 OK:** Returns user profile data.

## User Management Endpoints

### Get Users
- **Endpoint:** `/users`
- **Method:** `GET`
- **Description:** Retrieve a list of users.
- **Response:**
  - **200 OK:** Returns a list of users.

### Update User
- **Endpoint:** `/users/{user_id}`
- **Method:** `PUT`
- **Description:** Update user information.
- **Request Body:**
  ```json
  {
    "username": "string",
    "email": "string"
  }
  ```
- **Response:**
  - **200 OK:** User updated successfully.
  - **404 Not Found:** User not found.

## Resume Management Endpoints

### Create Resume
- **Endpoint:** `/resumes`
- **Method:** `POST`
- **Description:** Create a new resume.
- **Request Body:**
  ```json
  {
    "title": "string",
    "experience": "string",
    "education": "string",
    "skills": ["string"]
  }
  ```
- **Response:**
  - **201 Created:** Resume created successfully.

### Get Resumes
- **Endpoint:** `/resumes`
- **Method:** `GET`
- **Description:** Retrieve all resumes for the authenticated user.
- **Response:**
  - **200 OK:** Returns a list of resumes.

## Task Management Endpoints

### Create Task
- **Endpoint:** `/tasks`
- **Method:** `POST`
- **Description:** Create a new task.
- **Request Body:**
  ```json
  {
    "title": "string",
    "description": "string",
    "due_date": "string"
  }
  ```
- **Response:**
  - **201 Created:** Task created successfully.

### Get Tasks
- **Endpoint:** `/tasks`
- **Method:** `GET`
- **Description:** Retrieve all tasks for the authenticated user.
- **Response:**
  - **200 OK:** Returns a list of tasks.

## Progress Tracking Endpoints

### Get Progress
- **Endpoint:** `/progress`
- **Method:** `GET`
- **Description:** Retrieve the completion percentage of resumes.
- **Response:**
  - **200 OK:** Returns progress data.

## Scheduler Endpoints

### Set Task Deadline
- **Endpoint:** `/scheduler`
- **Method:** `POST`
- **Description:** Set a deadline for a task.
- **Request Body:**
  ```json
  {
    "task_id": "string",
    "due_date": "string"
  }
  ```
- **Response:**
  - **200 OK:** Deadline set successfully.

## Recommendation Endpoints

### Get Recommendations
- **Endpoint:** `/recommendations`
- **Method:** `GET`
- **Description:** Retrieve template and skill suggestions for resumes.
- **Response:**
  - **200 OK:** Returns recommendations data.

## Error Handling
All endpoints will return appropriate HTTP status codes and error messages for invalid requests or server errors.

## Conclusion
This API documentation provides a comprehensive overview of the endpoints available in the Resume Builder application. For further details on request and response formats, please refer to the individual endpoint descriptions.