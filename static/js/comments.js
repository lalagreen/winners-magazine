document.addEventListener("DOMContentLoaded", function () {
    const pathParts = window.location.pathname.split("/").filter(part => part); // Remove empty parts
    const articleId = pathParts[pathParts.length - 1]; // Get last part of URL

    console.log("Extracted articleId:", articleId); // Debugging

    if (!articleId || isNaN(articleId)) {
        console.error("Invalid articleId:", articleId);
        return; // Stop execution if articleId is invalid
    }

    const socket = new WebSocket(`ws://${window.location.host}/ws/comments/${articleId}/`);

    socket.onmessage = function (event) {
        const data = JSON.parse(event.data);
        const commentSection = document.getElementById("comment-section");
        const commentHTML = `<p><strong>${data.user}</strong>: ${data.content} (${data.created_at})</p>`;
        commentSection.innerHTML += commentHTML;
    };

    document.getElementById("send-comment").addEventListener("click", function () {
        const commentInput = document.getElementById("comment-input");
        const content = commentInput.value.trim();
        if (content !== "") {
            socket.send(JSON.stringify({ content }));
            commentInput.value = "";
        }
    });
});
