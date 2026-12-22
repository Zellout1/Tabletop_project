import { getPokemonImages, formatDexNumber } from "./helpers.js";
import { getPokemon } from "./pokemon-api.js";
import { setStatus } from "../../../../static/js/helpers.js";


/* =========================================
   1. GET HTML ELEMENTS
========================================= */
const page =  document.getElementById("pokemon-detail-page");

const pokemonSlug = page.dataset.pokemonSlug;

const elements = {
    status: document.getElementById("pokemon-detail-status"),
    content: document.getElementById("pokemon-detail-content"),
    
    number: document.getElementById("pokemon-detail-number"),
    name: document.getElementById("pokemon-detail-name"),
    family: document.getElementById("pokemon-detail-family"),
    types: document.getElementById("pokemon-detail-types"),


    image: document.getElementById("pokemon-detail-image"),


    stats:{
        hp: document.getElementById("stat-hp"),
        attack: document.getElementById("stat-attack"),
        defense: document.getElementById("stat-defense"),
        specialAttack: document.getElementById("stat-special-attack"),
        specialDefense: document.getElementById("stat-special-defense"),
        speed: document.getElementById("stat-speed"),
    },
    biology:{
        family: document.getElementById("biology-family"),
        form: document.getElementById("biology-form"),
        stage: document.getElementById("biology-stage"),
        size: document.getElementById("biology-size"),
        weight: document.getElementById("biology-weight"),
        eggHatchRate: document.getElementById("biology-egg-hatch-rate"),
        diet: document.getElementById("biology-diet"),
        rarity: document.getElementById("biology-rarity"),
    }
}


/* =========================================
   2. HELPER FUNCTIONS
========================================= */
//display value, handle fallback when value is missing
function displayValue(element, value){
    element.textContent = value ?? "---";
}


/* =========================================
   3. DISPLAY TYPES
========================================= */
function renderTypes(types){
    //Remove previous types
    elements.types.replaceChildren();

    const typeNames = [types?.primary, types?.secondary];

    //Create label for each type

    for( const typeName of typeNames){
        if(!typeName){
            continue;
        }
        
        const label = document.createElement("span");

        label.className= "pokemon-type";
        label.textContent = typeName;

        elements.types.appendChild(label);
    }
}


/* =========================================
   4. DISPLAY STATISTICS
========================================= */
function renderStats(stats){
    displayValue(elements.stats.hp , stats.hp);
    displayValue(elements.stats.attack , stats.attack);
    displayValue(elements.stats.defense , stats.defense);
    displayValue(elements.stats.specialAttack , stats.special_attack);
    displayValue(elements.stats.specialDefense , stats.special_defense);
    displayValue(elements.stats.speed , stats.speed);
}

/* =========================================
   5. DISPLAY BIOLOGY
========================================= */
function renderBiology(pokemon){
    displayValue(elements.biology.family, pokemon.family);
    displayValue(elements.biology.form, pokemon.form_type);
    displayValue(elements.biology.stage, pokemon.stage);
    displayValue(elements.biology.size, pokemon.biology.size);
    displayValue(elements.biology.weight, pokemon.biology.weight);
    displayValue(elements.biology.eggHatchRate, pokemon.biology.egg_hatch_rate);
    displayValue(elements.biology.diet, pokemon.biology.diet);
    displayValue(elements.biology.rarity, pokemon.biology.rarity);
}

/* =========================================
   6. DISPLAY THE COMPLETE POKEMON
========================================= */
function renderPokemon(pokemon){
    //Update identity formation
    displayValue(elements.number, formatDexNumber(pokemon.national_dex));
    displayValue(elements.name, pokemon.name);
    displayValue(elements.family, pokemon.family);
    
    //Update image
    const images = getPokemonImages(pokemon.slug);

    elements.image.alt = `Artwork of ${pokemon.name}`;

    //Hides image if external image is not loaded
    elements.image.onerror = function () {
        elements.image.hidden = true;
    }

    elements.image.hidden = false;
    elements.image.src = images.artwork;

    //Update remaining info
    renderTypes(pokemon.types);
    renderStats(pokemon.stats);
    renderBiology(pokemon);

    //Show completed page
    elements.content.hidden = false;
    setStatus(elements, "");
}

/* =========================================
   7. LOAD POKEMON FROM THE API
========================================= */
async function loadPokemonDetails() {
    setStatus(elements, "Loading Pokemon...");

    try {
        const pokemon = await getPokemon(pokemonSlug);

        renderPokemon(pokemon);
    } catch (error){
        console.error("Could not load Pokemon details:", error);
        setStatus(elements, error.message, true);
    }
}

/* =========================================
   8. INITIALIZE THE PAGE
========================================= */

loadPokemonDetails();