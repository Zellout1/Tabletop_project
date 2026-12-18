document.addEventListener("DOMContentLoaded", () =>{
    const contentList = document.getElementById("content-list");

    async function loadContent() {
        try {
            const response = await fetch(contentList.dataset.apiUrl);

            if(!response.ok){
                throw new Error(`Request failed ${response.status}`)
            }

            const data = await response.json();

            contentList.replaceChildren();

            if (data.items.length === 0){
                const message = document.createElement("p");
                message.textContent = "No Content Found";
                contentList.appendChild(message)
                return;
            }

            for (const entry of data.items){
                const article = document.createElement("article");

                const heading = document.createElement("h4");
                heading.textContent = entry.name;

                const details = document.createElement("p");
                details.textContent = `${entry.ruleset.name} - ${entry.content_type}`;

                article.appendChild(heading);
                article.appendChild(details);

                if (entry.description){
                    const description = document.createElement("p")
                    description.textContent = entry.description;
                    article.appendChild(description)
                }
            }

        }
        catch(error){
            console.error("Could not load content:", error);

            contentList.textContent = "Something went wrong while loading content"
        }
    }

    loadContent();
})