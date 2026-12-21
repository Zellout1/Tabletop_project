import { apiFetch } from "../../../../static/js/api.js";

/*
    Retrieve the Pokémon catalogue.

    Parameters:
        search: Search text
        page: Requested page
        perPage: Number of results per page
*/

export async function getPokemonCatalogue({
    search="",
    page = 1,
    perPage = 24
} = {}){

    const params= new URLSearchParams({
        q: search,
        page: page,
        per_page: perPage
    })

    return apiFetch(`/api/v1/pta3/pokemon?${params}`)
}

/*
    Retrieve individual pokemon by slug
*/
export async function getPokemon(slug) {
    return apiFetch(`/api/v1/pta3/pokemon/${encodeURIComponent(slug)}`)
}