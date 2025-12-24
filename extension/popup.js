document.getElementById("askBtn").addEventListener("click", async () => {
  let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  let url = tab.url;
  let question = document.getElementById("question").value;

  if (!question) {
    alert("Please enter a question.");
    return;
  }

  document.getElementById("answer").innerText = "Thinking...";

  chrome.storage.local.get(["backendUrl"], async (result) => {
    let backendUrl = result.backendUrl || "http://localhost:8000";

    try {
      let response = await fetch(`${backendUrl}/ask`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url, question })
      });

      let data = await response.json();
      document.getElementById("answer").innerText = data.answer;
    } catch (err) {
      document.getElementById("answer").innerText = "Error: " + err.message;
    }
  });
});