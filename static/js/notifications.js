document.addEventListener("DOMContentLoaded", function () {
    const socket = new WebSocket(`ws://${window.location.host}/ws/notifications/`);

    socket.onmessage = function (event) {
        const data = JSON.parse(event.data);
        showNotification(data.notification);
    };

    function showNotification(message) {
        const notificationBox = document.getElementById("notification-box");
        notificationBox.innerHTML = `<p>${message}</p>`;
        notificationBox.style.display = "block";

        setTimeout(() => {
            notificationBox.style.display = "none";
        }, 5000);
    }
});
