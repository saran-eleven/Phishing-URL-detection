document.getElementById("checkBtn").addEventListener("click", () => {
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const url = tabs[0].url;

    fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ url: url })
    })
    .then(response => response.json())
    .then(data => {
      document.getElementById("result").innerText =
        "Result: " + data.result + "\nConfidence: " + data.confidence;
    })
    .catch(() => {
      document.getElementById("result").innerText =
        "Backend not running!";
    });
  });
});
