
const menuToggle = document.getElementById("menuToggle");
const sidebar = document.getElementById("sidebar");

if (menuToggle && sidebar) {
    menuToggle.addEventListener("click", () => {
        sidebar.classList.toggle("open");
    });

    document.addEventListener("click", (event) => {
        const clickedOutside =
            !sidebar.contains(event.target) &&
            !menuToggle.contains(event.target);

        if (clickedOutside && window.innerWidth <= 900) {
            sidebar.classList.remove("open");
        }
    });
}
