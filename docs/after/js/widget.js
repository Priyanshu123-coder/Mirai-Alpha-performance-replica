(function () {
  function mountWidget() {
    var root = document.getElementById("widget-root");
    if (!root) return;
    var badge = document.createElement("div");
    badge.className = "widget-badge";
    badge.textContent = "Support widget loaded (placeholder)";
    root.appendChild(badge);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", mountWidget);
  } else {
    mountWidget();
  }
})();
