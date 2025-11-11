function fetchAndUpdateCounts() {

    fetch('/api/stats/live')
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.json();
        })
        .then(data => {
            const insideElement = document.getElementById('counter_inside');
            const outsideElement = document.getElementById('counter_outside');
            const counterDetected = document.getElementById('counter_detected');

            if (insideElement) {
                insideElement.textContent = data.count_inside || 0;
            }
            if (outsideElement) {
                outsideElement.textContent = data.count_outside || 0;
            }
            if (counterDetected) {
                counterDetected.textContent = data.counter_detected_person || 0;
            }
        })
        .catch(error => {
            // Log any errors to the browser console
            console.error('Error fetching counts:', error);
            // Optionally, you could display "Error" in the HTML
            document.getElementById('inside-count').textContent = 'Error';
            document.getElementById('outside-count').textContent = 'Error';
        });
}

document.addEventListener('DOMContentLoaded', fetchAndUpdateCounts);

update_Time = 10 // in ms
setInterval(fetchAndUpdateCounts, update_Time);