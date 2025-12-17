// This file contains JavaScript logic for managing task scheduling.

document.addEventListener('DOMContentLoaded', function() {
    const taskForm = document.getElementById('task-form');
    const taskList = document.getElementById('task-list');

    taskForm.addEventListener('submit', function(event) {
        event.preventDefault();
        const taskTitle = document.getElementById('task-title').value;
        const taskDueDate = document.getElementById('task-due-date').value;

        if (taskTitle && taskDueDate) {
            addTaskToList(taskTitle, taskDueDate);
            saveTaskToDatabase(taskTitle, taskDueDate);
            taskForm.reset();
        }
    });

    function addTaskToList(title, dueDate) {
        const listItem = document.createElement('li');
        listItem.textContent = `${title} - Due: ${dueDate}`;
        taskList.appendChild(listItem);
    }

    function saveTaskToDatabase(title, dueDate) {
        fetch('http://127.0.0.1:8000/api/v1/tasks/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ title, dueDate }),
        })
        .then(response => response.json())
        .then(data => {
            console.log('Task saved:', data);
        })
        .catch((error) => {
            console.error('Error saving task:', error);
        });
    }
});