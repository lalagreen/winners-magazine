document.addEventListener("DOMContentLoaded", function () {
    const articleId = window.location.pathname.split("/").slice(-2, -1)[0];
    const commentSection = document.getElementById("comment-section");
    const commentInput = document.getElementById("comment-input");
    const sendButton = document.getElementById("send-comment");

    const socket = new WebSocket(`ws://${window.location.host}/ws/comments/${articleId}/`);

    socket.onmessage = function (event) {
        const data = JSON.parse(event.data);
        const commentHTML = `<p><strong>${data.user}</strong>: ${data.content} (${data.created_at})</p>`;
        commentSection.innerHTML += commentHTML;
    };

    sendButton.addEventListener("click", function () {
        const content = commentInput.value.trim();
        if (content !== "") {
            socket.send(JSON.stringify({ content }));
            commentInput.value = "";
        }
    });
});
