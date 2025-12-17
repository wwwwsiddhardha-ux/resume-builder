// This file contains JavaScript logic for managing user profiles.

document.addEventListener('DOMContentLoaded', function() {
    const userProfileForm = document.getElementById('user-profile-form');
    const userProfileDisplay = document.getElementById('user-profile-display');

    // Fetch user profile data
    async function fetchUserProfile() {
        try {
            const response = await fetch('http://127.0.0.1:8000/api/v1/users/profile');
            if (!response.ok) throw new Error('Network response was not ok');
            const userData = await response.json();
            displayUserProfile(userData);
        } catch (error) {
            console.error('Error fetching user profile:', error);
        }
    }

    // Display user profile data
    function displayUserProfile(data) {
        userProfileDisplay.innerHTML = `
            <h2>User Profile</h2>
            <p><strong>Username:</strong> ${data.username}</p>
            <p><strong>Email:</strong> ${data.email}</p>
        `;
    }

    // Update user profile
    userProfileForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        const formData = new FormData(userProfileForm);
        const data = Object.fromEntries(formData.entries());

        try {
            const response = await fetch('http://127.0.0.1:8000/api/v1/users/profile', {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
            });
            if (!response.ok) throw new Error('Network response was not ok');
            const updatedData = await response.json();
            displayUserProfile(updatedData);
            alert('Profile updated successfully!');
        } catch (error) {
            console.error('Error updating user profile:', error);
        }
    });

    // Initialize the user profile display
    fetchUserProfile();
});