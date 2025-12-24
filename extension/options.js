document.addEventListener("DOMContentLoaded", () => {
  chrome.storage.local.get(["backendUrl"], (result) => {
    if (result.backendUrl) {
      document.getElementById("backendUrl").value = result.backendUrl;
    }
  });

  document.getElementById("saveBtn").addEventListener("click", () => {
    let backendUrl = document.getElementById("backendUrl").value;
    chrome.storage.local.set({ backendUrl }, () => {
      alert("Settings saved!");
    });
  });
});