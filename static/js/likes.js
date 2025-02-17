// Function to get CSRF token from cookies
function getCSRFToken() {
    let csrfToken = null;
    document.cookie.split(";").forEach(cookie => {
        let [name, value] = cookie.trim().split("=");
        if (name === "csrftoken") {
            csrfToken = value;
        }
    });
    return csrfToken;
}

document.addEventListener("DOMContentLoaded", function () {
    const likeArticleBtn = document.getElementById("like-article-btn");

    if (likeArticleBtn) {
        likeArticleBtn.addEventListener("click", function () {
            const articleId = this.dataset.articleId;
            fetch(`/like/article/${articleId}/`, {
                method: "POST",
                headers: {
                    "X-CSRFToken": getCSRFToken(),
                    "Content-Type": "application/json"
                }
            })
            .then(response => response.json())
            .then(data => {
                likeArticleBtn.innerHTML = `👍 Like (<span>${data.total_likes}</span>)`;
            })
            .catch(error => console.error("Error:", error));
        });
    }

    document.querySelectorAll(".like-comment-btn").forEach(btn => {
        btn.addEventListener("click", function () {
            const commentId = this.dataset.commentId;
            fetch(`/like/comment/${commentId}/`, {
                method: "POST",
                headers: {
                    "X-CSRFToken": getCSRFToken(),
                    "Content-Type": "application/json"
                }
            })
            .then(response => response.json())
            .then(data => {
                document.getElementById(`comment-like-count-${commentId}`).innerText = data.total_likes;
            })
            .catch(error => console.error("Error:", error));
        });
    });
});
