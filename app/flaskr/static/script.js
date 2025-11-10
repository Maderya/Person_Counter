const btn_counter = document.getElementById("btn-counter")
const counterText = document.getElementById("counter_value")

function updateCounter() {
    statusMessageElement.textContent = 'Fetching data...';

    // Use the direct path to the Flask route
    fetch('/get_count')
        .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            // Assuming your Flask route returns a simple object:
            // Example: {'count_inside': 10, 'count_outside': 5}

            const insideCount = data.count_inside || 0;
            const outsideCount = data.count_outside || 0;

            // Update the display element (adjust this based on how you want to show both)
            counterText.innerHTML = `
                Inside Count: **${insideCount}**
            `;

            alert("Update Counter Success")
        })
        .catch(error => {
            console.error('Error fetching count:', error);
            counterText.textContent = 'Current Count: ERROR';
            alert("Update Counter Failed")
        });
}

// Attach the updateCounter function to the button click event
if (btn_counter) {
    btn_counter.addEventListener('click', updateCounter);
}

// Run the update once when the script loads
updateCounter();