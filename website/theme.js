// Set the enhanced navigation layout before painting to avoid a mobile layout shift.
document.documentElement.classList.add("js");
// Restore the visitor's explicit choice before painting. Light is the brand default.
try {
  const savedTheme = localStorage.getItem("hanami-site-theme");
  if (savedTheme === "light" || savedTheme === "dark") {
    document.documentElement.dataset.theme = savedTheme;
  }
} catch {
  // Storage is optional; the page remains usable without it.
}
document.querySelector('meta[name="theme-color"]')?.setAttribute(
  "content", document.documentElement.dataset.theme === "dark" ? "#071323" : "#f4f7fb"
);
