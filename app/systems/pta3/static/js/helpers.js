const POKEMON_IMAGE_BASE = "https://img.pokemondb.net";

export function getPokemonImages(slug){
    return {
        artwork: `${POKEMON_IMAGE_BASE}/artwork/large/${slug}.jpg`,
        sprite: `${POKEMON_IMAGE_BASE}/sprites/black-white/normal/${slug}.png`,
        shinySprite: `${POKEMON_IMAGE_BASE}/sprites/black-white/shiny/${slug}.png`,
        animatedSprite: `${POKEMON_IMAGE_BASE}/sprites/black-white/anim/normal/${slug}.gif`,
        shinyAnimatedSprite: `${POKEMON_IMAGE_BASE}/sprites/black-white/anim/shiny/${slug}.gif`

    }
}


export function formatDexNumber(number){
    if (number === null || number === undefined){
        return "#---";
    }

    return `#${String(number).padStart(3,"0")}`
}