// resume-builder/resume-builder/frontend/src/js/resumeEditor.js

document.addEventListener('DOMContentLoaded', function() {
    const resumeForm = document.getElementById('resume-form');
    const previewButton = document.getElementById('preview-button');
    const resumePreview = document.getElementById('resume-preview');

    // Function to handle form submission
    resumeForm.addEventListener('submit', function(event) {
        event.preventDefault();
        const formData = new FormData(resumeForm);
        saveResume(formData);
    });

    // Function to save resume data
    function saveResume(data) {
        fetch('http://127.0.0.1:8000/api/v1/resumes/', {
            method: 'POST',
            body: data,
        })
        .then(response => response.json())
        .then(data => {
            console.log('Resume saved:', data);
            alert('Resume saved successfully!');
        })
        .catch(error => {
            console.error('Error saving resume:', error);
            alert('Error saving resume. Please try again.');
        });
    }

    // Function to preview resume
    previewButton.addEventListener('click', function() {
        const resumeData = new FormData(resumeForm);
        generatePreview(resumeData);
    });

    function generatePreview(data) {
        // Logic to generate and display resume preview
        let previewContent = '';
        data.forEach((value, key) => {
            previewContent += `<strong>${key}:</strong> ${value}<br>`;
        });
        resumePreview.innerHTML = previewContent;
    }
});