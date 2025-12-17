// This file contains JavaScript logic for handling recommendations.

document.addEventListener('DOMContentLoaded', function() {
    const recommendationContainer = document.getElementById('recommendation-container');
    const fetchRecommendationsButton = document.getElementById('fetch-recommendations');

    fetchRecommendationsButton.addEventListener('click', function() {
        fetchRecommendations();
    });

    function fetchRecommendations() {
        fetch('http://127.0.0.1:8000/api/v1/recommendations/recommendations')
            .then(response => {
                if (!response.ok) {
                    throw new Error('Network response was not ok');
                }
                return response.json();
            })
            .then(data => {
                displayRecommendations(data);
            })
            .catch(error => {
                console.error('There was a problem with the fetch operation:', error);
            });
    }

    function displayRecommendations(recommendations) {
        recommendationContainer.innerHTML = '';
        recommendations.forEach(recommendation => {
            const recommendationElement = document.createElement('div');
            recommendationElement.classList.add('recommendation');
            recommendationElement.textContent = recommendation;
            recommendationContainer.appendChild(recommendationElement);
        });
    }
});