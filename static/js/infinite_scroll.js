document.addEventListener("DOMContentLoaded", function () {
    const articleList = document.getElementById("article-list");
    let page = 2;
    let isLoading = false;
    let hasNext = true;
    let loadedArticleIds = new Set(); // Track loaded article IDs

    function loadArticles() {
        if (isLoading || !hasNext) return;
        isLoading = true;

        fetch(`/?page=${page}`, { headers: { "X-Requested-With": "XMLHttpRequest" } })
            .then(response => response.json())
            .then(data => {
                if (data.articles.length === 0) {
                    hasNext = false;
                    return;
                }

                data.articles.forEach(article => {
                    if (!loadedArticleIds.has(article.id)) {  // Prevent duplicates
                        loadedArticleIds.add(article.id);

                        let articleDiv = document.createElement("div");
                        articleDiv.classList.add("card", "mb-3");

                        articleDiv.innerHTML = `
                            <img src="${article.image_url}" class="card-img-top" alt="${article.title}">
                            <div class="card-body">
                                <h5 class="card-title">${article.title}</h5>
                                <p class="card-text">${article.content}</p>
                                <a href="/article/${article.id}" class="btn btn-primary">Read More</a>
                            </div>
                        `;

                        articleList.appendChild(articleDiv);
                    }
                });

                if (data.has_next) {
                    page++;
                } else {
                    hasNext = false;
                    window.removeEventListener("scroll", handleScroll);
                }

                isLoading = false;
            })
            .catch(error => {
                console.error("Error fetching articles:", error);
                isLoading = false;
            });
    }

    function handleScroll() {
        let scrollPosition = window.innerHeight + window.scrollY;
        let pageHeight = document.body.offsetHeight;

        if (scrollPosition >= pageHeight - 100) {
            loadArticles();
        }
    }

    if (hasNext) {
        window.addEventListener("scroll", handleScroll);
    }
});




