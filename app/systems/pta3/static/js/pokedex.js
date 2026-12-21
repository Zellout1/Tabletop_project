import { getPokemonCatalogue } from "./pokemon-api.js";


/* =========================================
   1. GET REFERENCES TO HTML ELEMENTS
========================================= */

// Store references to the HTML elements we need.
const elements = {
    searchForm: document.getElementById("pokedex-search-form"),
    searchInput: document.getElementById("pokedex-search-input"),

    pokemonList: document.getElementById("pokemon-list"),

    pokemonNumber: document.getElementById("pokemon-number"),
    pokemonName: document.getElementById("pokemon-name"),
    pokemonFamily: document.getElementById("pokemon-family"),
    pokemonTypes: document.getElementById("pokemon-types"),

    pokemonSprite: document.getElementById("pokemon-sprite"),
    artworkPlaceholder: document.getElementById("pokemon-artwork-placeholder"),

    status: document.getElementById("pokedex-status"),
    results: document.getElementById("results-count"),

    nextPage: document.getElementById("next-page"),
    previousPage: document.getElementById("previous-page"),
    currentPage: document.getElementById("current-page"),

    totalPokemon: document.getElementById("total-pokemon"),
    displayedPokemon: document.getElementById("displayed-pokemon")
}

/* =========================================
   2. STORE THE CURRENT POKEDEX STATE
========================================= */

const state = {
    search: new URLSearchParams(window.location.search).get("q") ?? "",
    page: 1,
    perPage: 24,

    pokemon: [],

    pagination: {
        page: 1,
        pages: 0,
        total: 0
    },

    selectedSlug: null
};

// Restore a search term from the URL, if one exists.
elements.searchInput.value = state.search;



/* =========================================
   3. HELPER FUNCTIONS
========================================= */
//Format national dex number
function formatDexNumber(number){
    if (number === null || number === undefined){
        return "#---";
    }

    return `#${String(number).padStart(3,"0")}`
}

//display a message above the pokemon list
function setStatus(message, isError =false){
    elements.status.textContent = message;
    elements.status.classList.toggle("is-error", isError)
}

//Clear the selected pokemon preview
function clearPokemonPreview(){
    state.selectedSlug = null;

    elements.pokemonNumber = "#---";
    elements.pokemonName = "No Pokémon selected";
    elements.pokemonFamily = "";

    elements.pokemonTypes.replaceChildren();

    elements.pokemonSprite.hidden = true;
    elements.artworkPlaceholder.hidden = false;
    elements.artworkPlaceholder.textContent = "Select a Pokémon"
}

/* =========================================
   4. SELECT A POKEMON
========================================= */
function selectPokemon(pokemon){

    state.selectedSlug = pokemon.slug;

    //Updates pokemon Preview
    elements.pokemonNumber = formatDexNumber(pokemon.national_dex);

    elements.pokemonName.textContent = pokemon.name;
    elements.pokemonFamily.textContent = pokemon.family ? `Family ${pokemon.family}` : ""; 

    //ToDo: update when artwork is in API
    elements.pokemonSprite.hidden = false;
    elements.pokemonSprite.src = `http://img.pokemondb.net/artwork/large/${pokemon.slug}.jpg`
    elements.artworkPlaceholder.hidden = true;
    elements.artworkPlaceholder.textContent = "Artwork to be added";

    //Remove previous type labels
    elements.pokemonTypes.replaceChildren();

    //Collect pokemon's types
    const types = [pokemon.types?.primary, pokemon.types?.secondary];

    //Create a label for each type
    for (const typeName of types){
        if(!typeName){
            continue;
        }

        const typeLabel = document.createElement("span");
        typeLabel.className = "pokemon-type";
        typeLabel.textContent = typeName;

        elements.pokemonTypes.appendChild(typeLabel);
    }

    //Update which entry appears selected in the list
    for (const item of elements.pokemonList.children){

        const isSelected = item.dataset.slug === pokemon.slug;

        item.classList.toggle("selected", isSelected)

        const button = item.querySelector(".pokemon-entry-select");

        button.setAttribute("aria-pressed", String(isSelected))
    }
}

/* =========================================
   5. CREATE THE POKEMON LIST
========================================= */
function renderPokemonList(){

    //Create temporary container for the new list
    const fragment = document.createDocumentFragment();

    //Go trough pokemon's received by api
    for(const pokemon of state.pokemon){

        //create one list item
        const item = document.createElement("li")

        item.className = "pokemon-entry";
        item.dataset.slug = pokemon.slug;


        //Create the button used to select pokemon
        const button = document.createElement("button");

        button.type = "button";
        button.className = "pokemon-entry-select";
        button.setAttribute("aria-pressed", "false");

        //Create national dex number
        const number = document.createElement("span");

        number.className = "pokemon-entry-number";
        number.textContent = formatDexNumber(pokemon.national_dex)

        //Create Pokemon name
        const name = document.createElement("span");

        name.className = "pokemon-entry-name";
        name.textContent = pokemon.name;

        //put number and name inside the button
        button.append(number, name);

        //Event listener for selecting pokemon on button click
        button.addEventListener("click", function () {
            selectPokemon(pokemon);
        });

        //add button to list item
        item.appendChild(button);

        //add the list to temporary container
        fragment.appendChild(item);
    }

    //Replace old list with new one
    elements.pokemonList.replaceChildren(fragment)
}

/* =========================================
   6. UPDATE PAGINATION AND COUNTERS
========================================= */

function updatePagination(){

    const current = state.pagination.page;
    const totalPages = state.pagination.pages;

    elements.previousPage.disabled = current <= 1;

    elements.nextPage.disabled = totalPages === 0 || current >= totalPages;

    elements.currentPage.textContent = `Page ${current} of ${totalPages || 1}`;
    elements.results.textContent = state.pagination.total;
    elements.displayedPokemon.textContent = state.pokemon.length;
}


/* =========================================
   7. LOAD DATA FROM THE API
========================================= */
async function loadPokemonCatalogue() {
    setStatus("Loading Pokémon...");
    try {
        const data = await getPokemonCatalogue({
            search: state.search,
            page: state.page,
            perPage: state.perPage
        });

        //store received data
        state.pokemon = data.pokemon;
        state.pagination = data.pagination;

        //generate Pokemon Display list
        renderPokemonList();

        //Update counters and pagination controls
        updatePagination();

        if(state.pokemon.length === 0 ){
            clearPokemonPreview();
            setStatus("No Pokémon found");
        } else {
            //Keep previous selection if still visible
            const previousSelection = state.pokemon.find(
                pokemon => pokemon.slug === state.selectedSlug
            );

            //Else select the first pokemon in displayed list
            selectPokemon(previousSelection ?? state.pokemon[0]);

            setStatus("")
        }


    } catch (error){
        console.error("Could not load Pokemon:", error);

        state.pokemon = [];

        renderPokemonList();
        clearPokemonPreview();

        setStatus(error.message, true);
    }
}

/* =========================================
   8. SEARCH AND PAGINATION EVENTS
========================================= */

//handle search from
elements.searchForm.addEventListener("submit", function(event){
    //disables normal submission
    event.preventDefault();

    state.search = elements.searchInput.value.trim();

    //Start searching from the first page
    state.page = 1;

    loadPokemonCatalogue();
});

//Handle previous page button
elements.previousPage.addEventListener("click", function(){
    if (state.page > 1){
        state.page--;
        loadPokemonCatalogue();
    }
});

//handle next page button
elements.nextPage.addEventListener("click", function(){
    if(state.page < state.pagination.pages){
        state.page ++;
        loadPokemonCatalogue();
    }
})


/* =========================================
   9. INITIALIZE THE POKEDEX
========================================= */
loadPokemonCatalogue()