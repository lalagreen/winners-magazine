document.addEventListener("DOMContentLoaded", function () {
    const themeToggle = document.getElementById("theme-toggle");
    const htmlElement = document.documentElement;
    const navbar = document.getElementById("navbar");
    const savedTheme = localStorage.getItem("theme") || "light";

    function updateNavbarTheme(theme) {
        if (theme === "dark") {
            navbar.classList.remove("bg-light");
            navbar.classList.add("bg-dark", "navbar-dark");
        } else {
            navbar.classList.remove("bg-dark", "navbar-dark");
            navbar.classList.add("bg-light");
        }
    }

    htmlElement.setAttribute("data-bs-theme", savedTheme);
    themeToggle.innerHTML = savedTheme === "dark" ? "☀️" : "🌙";
    updateNavbarTheme(savedTheme);

    themeToggle.addEventListener("click", () => {
        let currentTheme = htmlElement.getAttribute("data-bs-theme");
        let newTheme = currentTheme === "light" ? "dark" : "light";

        htmlElement.setAttribute("data-bs-theme", newTheme);
        localStorage.setItem("theme", newTheme);
        themeToggle.innerHTML = newTheme === "dark" ? "☀️" : "🌙";
        updateNavbarTheme(newTheme);
    });
});

