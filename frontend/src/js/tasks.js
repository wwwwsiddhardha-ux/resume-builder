// This file contains JavaScript logic for managing tasks.

document.addEventListener('DOMContentLoaded', function() {
    const taskForm = document.getElementById('task-form');
    const taskList = document.getElementById('task-list');

    taskForm.addEventListener('submit', function(event) {
        event.preventDefault();
        const taskTitle = document.getElementById('task-title').value;
        const taskDescription = document.getElementById('task-description').value;
        const dueDate = document.getElementById('due-date').value;

        createTask(taskTitle, taskDescription, dueDate);
    });

    function createTask(title, description, dueDate) {
        const taskData = {
            title: title,
            description: description,
            due_date: dueDate,
            status: 'pending'
        };

        fetch('http://127.0.0.1:8000/api/v1/tasks/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(taskData)
        })
        .then(response => response.json())
        .then(data => {
            addTaskToList(data);
            taskForm.reset();
        })
        .catch(error => console.error('Error creating task:', error));
    }

    function addTaskToList(task) {
        const listItem = document.createElement('li');
        listItem.textContent = `${task.title} - ${task.description} (Due: ${task.due_date})`;
        taskList.appendChild(listItem);
    }

    function fetchTasks() {
        fetch('http://127.0.0.1:8000/api/v1/tasks/')
            .then(response => response.json())
            .then(data => {
                data.forEach(task => addTaskToList(task));
            })
            .catch(error => console.error('Error fetching tasks:', error));
    }

    fetchTasks();
});