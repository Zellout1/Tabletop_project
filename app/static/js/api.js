export async function apiFetch(url, options = {}) {
    //Prepare the request headers
    const headers = new Headers(options.headers);

    //Tell flask that we expect JSON
    headers.set("Accept", "application/json");

    //send http request
    const response = await fetch(url, {...options, headers});

    //determine what we received
    const contentType = response.headers.get("content-type") || "";

    let data = null;

    //Convert's response into the usable data
    if (response.status !== 204){

        if (contentType.includes("application/json")){
            data = await response.json()
        } else {
            data = await response.text()
        }
    }

    //Check that the HTTP request succeeded
    if(!response.ok){

        const errorMessage = data && typeof data == "object" && data.error 
        ? data.error
        : `Request failed with status ${response.status}`;

        throw new Error(errorMessage);
    }

    return data;
}