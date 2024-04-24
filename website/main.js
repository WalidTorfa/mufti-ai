document.getElementById('queryForm').addEventListener('submit', function(event) {
    event.preventDefault();
    const text = document.getElementById('textQuery').value;
    const k = document.getElementById('kValue').value;

    // Construct the URL with query parameters
    const url = new URL("http://localhost:1234/fasser");
    const params = { text: text, k: k };
    url.search = new URLSearchParams(params).toString();

    fetch(url)
    .then(response => response.json())  // Assuming your server responds with JSON
    .then(data => {
        const versesDiv = document.getElementById('verses');
        versesDiv.innerHTML = ""; // Clear previous results

        // Assuming 'data' is an object containing arrays 'اية' and 'تفسير'
        data.اية.forEach((verse, index) => {
            const div = document.createElement('div');
            div.innerHTML = `<strong>آية:</strong> ${verse} <br> <strong>تفسير:</strong> ${data.تفسير[index]}`;
            versesDiv.appendChild(div);
        });
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('verses').innerText = "Failed to fetch results";
    });
});
